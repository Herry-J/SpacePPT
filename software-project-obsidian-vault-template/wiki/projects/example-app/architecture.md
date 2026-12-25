---
type: architecture
project: example-app
status: reviewed
created: 2026-12-25
updated: 2026-12-25
sources:
  - raw/sources/2026-12-25-example-app-kickoff.md
confidence: high
tags: [project, example]
---

# 架构

```mermaid
flowchart LR
  Web[web 前端] --> API[api-server]
  API --> DB[(PostgreSQL)]
  API --> Worker[worker 异步通知]
```

- 选 PostgreSQL：任务数据关系复杂，团队熟悉。见 [[wiki/projects/example-app/decisions/0001-use-postgresql|ADR-0001]]。
- 先不上 Kubernetes：单机 Docker Compose 足够，降低运维成本。
