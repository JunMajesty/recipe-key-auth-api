# 系统架构简图

```
HTTP -> 路由层 -> 资源/处理层 -> ORM -> SQLite
```

分层沿用上游 `haukurk/flask-restapi-recipe` 的设计，由原作者负责。本 fork 的改动集中在存储层（替换为本地 SQLite）、加入服务端分页与显式校验、补充集成测试与文档。
