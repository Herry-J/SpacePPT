#!/usr/bin/env python3
"""知识库健康检查：断链、缺 frontmatter、inbox 积压、长期未更新。

用法：python3 scripts/check_vault.py [vault路径]
退出码：0 正常；1 有断链或缺 frontmatter。
"""
import re
import sys
from datetime import date
from pathlib import Path

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
EXCLUDE = {".obsidian", ".claude", ".agents", "templates", ".git"}
md_files = [p for p in root.rglob("*.md") if not (set(p.relative_to(root).parts) & EXCLUDE)]
stems = {p.stem for p in md_files}
rel_paths = {str(p.relative_to(root))[:-3] for p in md_files}

broken, missing_fm, stale = [], [], []
link_re = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
for p in md_files:
    text = p.read_text(encoding="utf-8", errors="ignore")
    text_nocode = re.sub(r"```.*?```", "", text, flags=re.S)
    text_nocode = re.sub(r"`[^`]*`", "", text_nocode)
    for target in link_re.findall(text_nocode):
        target = target.strip()
        if "{{" in target or target.startswith("http"):
            continue
        ok = target in rel_paths or target in stems or (root / (target + ".md")).exists()
        if not ok:
            broken.append(f"{p.relative_to(root)} -> [[{target}]]")
    rel = p.relative_to(root)
    if rel.parts[0] == "wiki" and "_template-project" not in rel.parts:
        if not text.startswith("---"):
            missing_fm.append(str(rel))
        else:
            head = text.split("---", 2)[1]
            for key in ("type:", "status:", "updated:"):
                if key not in head:
                    missing_fm.append(f"{rel} 缺 {key}")
            m = re.search(r"updated:\s*(\d{4})-(\d{2})-(\d{2})", head)
            if m:
                age = (date.today() - date(int(m.group(1)), int(m.group(2)), int(m.group(3)))).days
                if age > 180:
                    stale.append(f"{rel} 已 {age} 天未更新")

inbox = [p.name for p in (root / "00-inbox").glob("*") if p.is_file() and p.name != "README.md"] if (root / "00-inbox").exists() else []

print(f"扫描 {len(md_files)} 个 Markdown 文件")
print(f"inbox 待整理：{len(inbox)} 个" + (f"（{', '.join(inbox)}）" if inbox else ""))
for title, items in [("断链", broken), ("缺 frontmatter", missing_fm), ("长期未更新（>180天）", stale)]:
    print(f"\n{title}：{len(items)}")
    for i in items:
        print(f"  - {i}")
sys.exit(1 if (broken or missing_fm) else 0)
