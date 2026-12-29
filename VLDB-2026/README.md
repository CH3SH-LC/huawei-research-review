# VLDB 2026 论文核查

[English](index.en.md) · [出版目录](https://www.vldb.org/pvldb/vol19.html) · [核验方法](VERIFY.md)

按出版原件核对，一级为影响主要结论的反例，二级为局部实质问题，三级为可定位的文字或图表标注问题。只收录署名与问题均可由原件确认的论文，不推断研究动机。

## 一级 · Sparse Neighborhood Graph-Based Approximate Nearest Neighbor Search Revisited: Theoretical Analysis and Optimization

[一维均匀样本的稀疏邻域图是一条链，定理 2 的对数步数保证不成立](reports/v19-p2817-zhou.zh.md)

[PDF](papers/v19-p2817-zhou.pdf) · [PVLDB 19(10): 2817 - 2830](https://doi.org/10.14778/3828612.3828634) · [Python](checks/v19-p2817-zhou.py)

## 二级 · SVFusion: A CPU-GPU Co-Processing Architecture for Large-Scale Real-Time Vector Search

[每秒一万次请求时，四组 p99 延迟比只有一组落在正文区间内](reports/v19-p1074-yang.zh.md)

[PDF](papers/v19-p1074-yang.pdf) · [PVLDB 19(5): 1074 - 1087](https://doi.org/10.14778/3796195.3796216) · [Python](checks/v19-p1074-yang.py)

## 二级 · A Unified Bandwidth Orchestration Framework for Hierarchical Data Storage Systems

[表 7 的银行负载在 T3 上降低了抖动，但吞吐量也下降了约 6.26%](reports/v19-p4209-zhang.zh.md)

[PDF](papers/v19-p4209-zhang.pdf) · [PVLDB 19(12): 4209 - 4222](https://doi.org/10.14778/3827998.3828027) · [Python](checks/v19-p4209-zhang.py)

## 二级 · Hermes at Scale: Powering Distributed Queries with a Unified Memory Fabric

[同一轮 22 条查询的总耗时给出 11.46 倍加速，正文写 9 倍](reports/v19-p3969-gubner.zh.md)

[PDF](papers/v19-p3969-gubner.pdf) · [PVLDB 19(12): 3969 - 3981](https://doi.org/10.14778/3827998.3828009) · [Python](checks/v19-p3969-gubner.py)

## 二级 · K2+: A Multi-Region OLTP Database with Disaggregated Storage for High Availability and Strong Consistency

[图 17 的同步复制吞吐降幅约为 48% 到 72%，超过正文所称的 42% 上限](reports/v19-p3860-song.zh.md)

[PDF](papers/v19-p3860-song.pdf) · [PVLDB 19(12): 3860 - 3873](https://doi.org/10.14778/3827998.3828001) · [Python](checks/v19-p3860-song.py)

## 二级 · BBC: Improving Large-k Approximate Nearest Neighbor Search with a Bucket-Based Result Collector

[图 9 的约 32 和 18 毫秒属于同一算法加入 BBC 前后的对照](reports/v19-p3468-yin.zh.md)

[PDF](papers/v19-p3468-yin.pdf) · [PVLDB 19(11): 3468 - 3482](https://doi.org/10.14778/3836663.3836702) · [Python](checks/v19-p3468-yin.py)

## 三级 · No Silver Bullet: Boosting GaussDB Performance on the 30TB TPC-H Workload

[两级邮箱节省的逻辑连接倍数为两端并行度之积](reports/v19-p4036-zeyl.zh.md)

[PDF](papers/v19-p4036-zeyl.pdf) · [PVLDB 19(12): 4036 - 4048](https://doi.org/10.14778/3827998.3828014) · [Python](checks/v19-p4036-zeyl.py)

## 三级 · DBAgent: An RL-Based Agent for Autonomous Database Operations and Maintenance

[银行试点的月份与图 11 不符，平均处理时间同时标为秒和分钟](reports/v19-p3928-chen.zh.md)

[PDF](papers/v19-p3928-chen.pdf) · [PVLDB 19(12): 3928 - 3940](https://doi.org/10.14778/3827998.3828006) · [Python](checks/v19-p3928-chen.py)

