# AGENTS.md — 知识库共同规则

本文件是所有 AI 助手（Claude Code、Codex、Cursor 等）操作本 vault 的共同规则。`CLAUDE.md` 只指向这里，不要在别处复制一份规则，避免漂移。

## 角色分工

- 人负责：收集资料、提问题、确认重要结论。
- AI 负责：归档、摘要、交叉引用、一致性维护、体检报告。所有记账工作归 AI。
- Obsidian 负责：人看的界面（双链、图谱、搜索）。内容永远是纯 Markdown + YAML frontmatter，不依赖专有数据库。

## 三层结构（不可混淆）

1. `00-inbox/` 暂存区：未整理的原始资料。唯一允许混乱的地方。
2. `raw/` 原始资料层：归档后**只读**。永远不改写、不润色、不删除原文；纠错写在 Wiki 层并注明。
3. `wiki/` 知识层：AI 维护的结构化页面。每条重要结论必须能追溯到 `raw/` 来源或代码路径+commit。

## 每次会话的读取顺序

1. `hot.md`（最近上下文）→ 2. `index.md`（全库地图）→ 3. 相关项目的 `overview.md` + `current-state.md` → 4. 按需深入模块/API/决策页。
不要一上来全库扫描；先用 index 定位，再读具体页。上下文是钱。

## Frontmatter 规范（wiki/ 下每页必填）

```yaml
---
type: project-overview | current-state | architecture | module | api | data-model | adr | runbook | troubleshooting | changelog | concept | query | index
project: <slug>          # 概念页可省略
status: draft | reviewed | stale | archived
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources:                 # raw 路径或外部链接，可为空但要说明
  - raw/sources/xxxx.md
confidence: high | medium | low
tags: []
---
```

涉及代码的页面额外加：`repo:`（仓库路径或 URL）、`commit:`（核实时的 commit 短哈希）、`verified_at:`（核实日期）。

## Ingest：整理原始资料

触发：用户说「整理 inbox」或指定某个文件。步骤：

1. 盘点 `00-inbox/`（忽略 README），逐个判断类型：需求/会议/接口文档/报错/文章/决策/其他。
2. 原文归档到 `raw/` 对应子目录，命名 `YYYY-MM-DD-<slug>.md`（非 md 文件保留原扩展名）。归档后原文只读。
3. 提取事实、决策、待办、矛盾点。先搜索现有 Wiki 页，能更新就不新建，避免重复页。
4. 创建/更新 Wiki 页：结论先行，关键事实后标注来源，如 `（来源：[[raw/sources/2026-12-25-xxx]]）`。
5. 补双链：项目页 ↔ 模块页 ↔ 概念页 ↔ ADR。链接用完整路径加显示名，如 `[[wiki/projects/my-app/architecture|架构]]`，避免同名页歧义。
6. 更新 `index.md`（新项目/新概念）、`hot.md`（最近动态）、`log.md`（追加一行：日期、动作、涉及页面）。
7. inbox 原文件在归档成功后删除（内容已在 raw/ 留存）；删除前确认归档文件存在。
8. 向用户汇报：整理了几份、更新了哪些页、发现什么矛盾、什么需要人确认。新页默认 `status: draft`。

## Query：基于知识库回答

1. 先查 `index.md` 和相关 Wiki 页，再决定要不要读 raw 原文或代码。
2. 回答引用具体页面；Wiki 里没有的就明说没有，不要用模型记忆冒充库内知识。
3. 发现页面过期或自相矛盾时，当场指出，并提议更新。
4. 有复用价值的结论，经用户同意存入 `wiki/queries/`，并链回相关项目页。

## Lint：知识库体检

1. 先跑 `python3 scripts/check_vault.py`（断链、缺 frontmatter、inbox 积压、长期未更新）。
2. 再人工判断：重复概念、孤儿页、过期结论（`verified_at` 超过 90 天的代码结论重点查）、缺来源的断言、ADR 与现状不一致。
3. 先给报告（问题、影响、建议），用户确认后再批量修复；删除和合并页面必须逐项确认。

## 代码同步（project-sync）

触发：用户说「把 <仓库> 同步到项目 <slug>」。原则：**Wiki 存结论层，代码留在仓库里。**

1. 记录仓库路径、当前分支和 commit 短哈希，写入项目页 frontmatter。
2. 梳理模块：职责、入口文件、关键路径、对外接口、依赖关系，一模块一页放 `modules/`。
3. 架构、API、数据模型页只写稳定结论和「为什么」，不复制大段源码；需要细节时给文件路径。
4. 区分事实与推断：代码里能验证的标 `confidence: high`；推测的标 `low` 并写明依据。
5. 绝不写入：密钥、token、`.env` 内容、客户数据。遇到先提醒用户脱敏。
6. 同步后更新 `current-state.md` 和 `changelog.md`，并在 log 追加记录。

## 写作与命名

- 内容用中文，技术名词保留英文；文件名用英文小写加连字符（项目 slug、模块名），页面标题用中文。
- 一页一个主题；页面超过约 300 行就拆分并用 `_index.md` 导航。
- 结论先行，细节在后；表格只用于真正并列的信息。
- 日期一律 `YYYY-MM-DD`；「最近」「目前」后面必须跟具体日期。

## 安全边界

- 删除、合并、重命名 Wiki 页，修改本文件和 `index.md` 结构：先经用户确认。
- 不自动 `git push`；可以建议 commit 信息，由用户决定。
- 外部资料（网页、文章）先归档到 raw 再引用；引用时标注出处和日期，警惕过期信息。
