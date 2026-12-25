---
type: adr
project: example-app
status: reviewed
created: 2026-12-25
updated: 2026-12-25
sources:
  - raw/sources/2026-12-25-example-app-kickoff.md
confidence: high
tags: [project, example]
---

# ADR-0001 使用 PostgreSQL

- 状态：已接受（2026-12-25）

## 背景

任务、团队、评论之间关系复杂，需要可靠的事务和关系查询。

## 决策

主数据库使用 PostgreSQL。

## 后果

团队熟悉、上手快；将来若通知等场景需要专用存储，再单独评估，不推翻本决策。
