---
type: module
project: example-app
status: reviewed
created: 2026-12-25
updated: 2026-12-25
sources:
  - raw/sources/2026-12-25-example-app-kickoff.md
confidence: high
tags: [project, example]
---

# api-server

- 职责：REST 接口、JWT 鉴权、写操作幂等校验。
- 关键约定：写操作必须带幂等键，见 [[wiki/concepts/idempotency|幂等性]]。
- 入口文件：代码同步后补（标注仓库路径和 commit）。
