# recipe-key-auth-api



## 真实改造点

上游是关于 API Key 认证的 Flask 配方，示例资源模型简单，缺少端到端测试与分页。

具体改动：基于其资源模型思路构建可运行的 SQLite API，加入分页、集成测试与压测；API Key 认证设计归功于原作者（本 fork 聚焦资源层的可复现改造）。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
