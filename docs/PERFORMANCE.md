# 性能对比

脚本 `scripts/benchmark.py`，原始数据 `docs/benchmark_raw.txt`。

- 数据：真实 SQLite 磁盘库 50000 行。
- 对比：上游式无界全表查询 vs fork 式分页 LIMIT 20。
- 方法：预热后各 50 次取中位数。

具体数字以 `docs/benchmark_raw.txt` 为准。这是查询层微基准，不含 HTTP/序列化开销，来自本机单次运行。
