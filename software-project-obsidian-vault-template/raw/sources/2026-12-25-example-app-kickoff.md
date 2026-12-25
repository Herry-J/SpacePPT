---
type: source
created: 2026-12-25
source: 示例会议纪要（虚构）
tags: [example]
---

# Example App 立项会纪要（示例原文）

- 目标：给小团队做一个任务协作工具，先做 Web 版。
- 技术选型：后端 Node.js + PostgreSQL，前端 React。选 PostgreSQL 是因为任务数据关系复杂，且团队熟悉。
- 模块划分：api-server（接口）、web（前端）、worker（异步通知）。
- 接口约定：REST，JWT 鉴权；写操作必须支持幂等键，避免重复提交。
- 部署：Docker Compose 单机部署，先不上 Kubernetes。
- 风险：通知量上来后 worker 可能成为瓶颈，先观察。
