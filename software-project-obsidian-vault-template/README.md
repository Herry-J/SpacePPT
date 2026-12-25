# 软件项目 Obsidian 知识库模板

一套给「人 + AI」共用的软件项目知识库：你平时把原始资料随手丢进 `00-inbox/`，AI 按 `AGENTS.md` 的规则把它整理进 `wiki/`；之后你在 Obsidian 里看图谱和双链，Claude Code / Codex / Cursor 直接读 Markdown。

核心理念（LLM Wiki）：**原始资料是素材，Wiki 才是成品。** 知识编译一次、持续积累，而不是每次提问都从碎片里重新拼。

## 快速开始（5 分钟）

1. 解压后用 Obsidian 打开这个文件夹：`Open folder as vault`。
2. 先看示例：[[wiki/projects/example-app/overview|示例项目]]，以及它对应的原始资料 `raw/sources/2026-12-25-example-app-kickoff.md`。看懂后可整夹删除示例。
3. 新建你的项目（任选其一）：
   - 对 AI 说：`用 new-project 技能新建项目 <slug>，中文名 <名称>，仓库路径 <path>`
   - 或命令行：`python3 scripts/new_project.py my-app --name "我的应用"`
4. 把资料丢进 `00-inbox/`（需求、会议纪要、接口文档、报错日志、网页剪藏、截图说明都可以），然后对 AI 说：`整理 inbox`。
5. 提问时对 AI 说：`基于知识库回答：<问题>，引用页面`；定期说：`给知识库做一次 lint`。

## 目录地图

```text
00-inbox/     暂存区：随手丢，AI 整理后归档（唯一可以乱的地方）
raw/          原始资料层：归档后只读，永不改写，是事实来源
wiki/
  projects/   每个软件项目一个文件夹（概览/架构/模块/API/数据/决策/运维/排障）
  concepts/   跨项目复用的技术概念
  queries/    值得保存的问答结论
templates/    Obsidian 核心 Templates 插件的模板（已预配置目录）
scripts/      new_project.py 新建项目；check_vault.py 健康检查
.agents/skills/  通用技能（Codex / DeepSeek Harness 发现）：ingest / query / lint / project-sync / new-project
.claude/skills/  同一份技能的 Claude Code 镜像（内容一致，改技能时两边同步）
AGENTS.md     所有 AI 的共同规则（Codex/Cursor 等直接读）
CLAUDE.md     Claude Code 入口，指向 AGENTS.md
index.md      全库入口地图（AI 先读）
hot.md        最近上下文（AI 先读，人也先看这个）
log.md        整理日志（只追加）
```

## 日常三个动作

| 动作 | 你说的话 | AI 做什么 |
|---|---|---|
| Ingest 整理 | `整理 inbox` / `把这个文件整理进知识库` | 归档原文到 `raw/`，提取事实，创建/更新 Wiki 页，补双链，更新 index/hot/log |
| Query 提问 | `基于知识库回答：…` | 先查 Wiki，引用页面作答；有价值的结论存回 `wiki/queries/` |
| Lint 体检 | `给知识库做一次 lint` | 跑 `scripts/check_vault.py`，查断链、过期、矛盾、缺来源，先报告后修复 |

代码同步单独一句：`把 <仓库路径> 同步到项目 <slug>`。AI 会记录当前 commit、模块职责、入口文件和依赖，结论标注代码路径；密钥和 `.env` 内容永不写入。

## 把代码仓库接进来

在每个代码仓库的 `CLAUDE.md` / `AGENTS.md` 里加一段（改成你的路径）：

```markdown
## 项目知识库
- Vault 路径：~/path/to/this-vault
- 动架构、接口、数据模型前，先读 vault 的 wiki/projects/<slug>/overview.md 和 current-state.md
- 改了行为、接口或部署方式后，同步更新对应 Wiki 页，并标注本次 commit
- 重要取舍写 ADR 到 wiki/projects/<slug>/decisions/，不要只留在聊天里
```

## 备份与隐私

- 建议把整个 vault 放进一个**私有** Git 仓库；`.gitignore` 已排除 Obsidian 工作区状态和本地文件。
- 不要把密钥、token、客户数据、完整生产日志放进知识库；日志先脱敏，只留关键片段。
- AI 整理出的页面默认 `status: draft`，你确认后改 `reviewed`；删除、合并页面和改规则需要你批准（规则写在 `AGENTS.md`）。

## 对接不同 Agent（Claude Code / Codex / DeepSeek Harness 等）

对接靠两个开放约定，不需要插件或 API：根目录 `AGENTS.md`（长期规则）+ `.agents/skills/*/SKILL.md`（任务流程）。本模板两样都备好了，Claude Code 另有 `CLAUDE.md` 和 `.claude/skills/` 镜像。

| Agent | 读的规则文件 | 发现技能的目录 | 在 vault 里启动 |
|---|---|---|---|
| Claude Code | `CLAUDE.md`（指向 AGENTS.md） | `.claude/skills/` | `cd <vault> && claude` |
| Codex | `AGENTS.md` | `.agents/skills/` | `cd <vault> && codex` |
| DeepSeek Harness (dsh) | `AGENTS.md`（也读 CLAUDE.md） | `.agents/skills/`（或 `.dsh/skills/`） | `cd <vault> && dsh` |
| Cursor / OpenCode 等 | 多数读 `AGENTS.md` | 多数读 `.agents/skills/` | 在 vault 目录打开 |

两种用法：

1. **整理/提问时在 vault 里启动 agent**：它自动读规则和技能，你说「整理 inbox」即可。建议把 vault 初始化为独立 Git 仓库，agent 定位项目根更可靠，也方便回滚 AI 的修改。
2. **写代码时在代码仓库里启动 agent**：在仓库的 `AGENTS.md` / `CLAUDE.md` 加上一节的「项目知识库」指针。注意沙箱权限：vault 在仓库目录之外时，要把 vault 加为可写目录（如 Claude Code 的 `--add-dir <vault>`、Codex 配置里的工作区可写根目录），否则 agent 只能读不能回写。

想让任何会话都知道知识库在哪，在全局规则文件（`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md`、`~/.dsh/AGENTS.md` 或 `~/.agents/AGENTS.md`）加一行：

```markdown
- 个人软件项目知识库在 ~/path/to/vault，规则见其 AGENTS.md；涉及项目背景、架构、决策时先查 wiki/projects/<slug>/。
```

## 可选插件（不装也能用）

Obsidian Git（自动备份）、Dataview（按 frontmatter 查询）、Templater（增强模板）、Web Clipper（网页剪藏到 `00-inbox/`）。模板本身只依赖核心功能和纯 Markdown，不绑定任何插件或向量数据库。
