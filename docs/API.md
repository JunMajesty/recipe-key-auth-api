# API 接口文档

基于真实路由（`app/` 目录）。基础路径 `/api`。

- `POST /api` — 新建
- `GET /api` — 列表（分页 `limit`/`offset`）
- `GET /api/meta/count` — 总数（本 fork 新增）
- `GET /api/<id>` — 按 id 读取
- `PUT /api/<id>` — 更新
- `DELETE /api/<id>` — 删除
- `GET /ping` — 健康检查（FastAPI 版）

字段来自上游真实模型，见 `docs/ERD.md`。
