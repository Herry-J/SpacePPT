---
type: concept
status: reviewed
created: 2026-12-25
updated: 2026-12-25
sources:
  - raw/sources/2026-12-25-example-app-kickoff.md
confidence: high
tags: [concept, api]
---

# 幂等性

同一请求执行一次和执行多次，效果相同。写接口通过幂等键（客户端生成的唯一 ID）去重，避免网络重试造成重复创建。

应用：[[wiki/projects/example-app/api|Example App API]] 要求所有写操作支持幂等键。
