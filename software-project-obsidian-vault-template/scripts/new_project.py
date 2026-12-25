#!/usr/bin/env python3
"""从 _template-project 新建项目骨架。

用法：python3 scripts/new_project.py my-app --name "我的应用"
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("slug")
ap.add_argument("--name", default=None)
args = ap.parse_args()

if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.slug):
    sys.exit("slug 只能用英文小写、数字和连字符，例如 my-app")
src = root / "wiki/projects/_template-project"
dst = root / "wiki/projects" / args.slug
if dst.exists():
    sys.exit(f"已存在：{dst}")
shutil.copytree(src, dst)
name = args.name or args.slug
for p in dst.rglob("*.md"):
    t = p.read_text(encoding="utf-8")
    t = t.replace("{{PROJECT_SLUG}}", args.slug).replace("{{PROJECT_NAME}}", name).replace("{{DATE}}", date.today().isoformat())
    p.write_text(t, encoding="utf-8")

index = root / "index.md"
if index.exists():
    t = index.read_text(encoding="utf-8")
    line = f"- [[wiki/projects/{args.slug}/overview|{name}]] — （一句话定位，待补）\n"
    if "## 跨项目知识" in t and line not in t:
        index.write_text(t.replace("## 跨项目知识", line + "\n## 跨项目知识", 1), encoding="utf-8")
print(f"已创建 wiki/projects/{args.slug}/，并登记到 index.md。下一步：补 overview 基本信息，或让 AI 同步代码仓库。")
