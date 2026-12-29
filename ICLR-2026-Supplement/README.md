# ICLR 2026 · 华为署名论文逐篇复核（补查）

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

原 132 份报告的第一轮复核保留了 [90 篇](../ICLR-2026/README.md)。本次在另外 4 篇会议原件中找到不同于旧疑点的新证据，原 132 篇中累计 94 篇有可核实问题。旧疑点仍证据不足。其余收录作品来自原先未出报告的稿件或会议补查。

[原编号 244 → I001](reports/I001.md) | [原编号 346 → I044](reports/I044.md) | [原编号 232 → I056](reports/I056.md) | [原编号 220 → I065](reports/I065.md)

此批共收录 **18 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 1 |
| II · 局部实质问题 | 12 |
| III · 标注、引文或排印问题 | 5 |

## I · 主要结论须修正或补充条件

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I050 | [Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning](reports/I050.md) | 定理 4.2 的证明漏掉散度项，两个上界也推不出两项互信息同时最大化 | [PDF](papers/I050.pdf) · [核验](checks/I050.py) |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I001 | [UIS-Digger: Towards Comprehensive Research Agent Systems for Real-world Unindexed Information Seeking](reports/I001.md) | 图 4 记录了训练前的 crawl 调用，正文却称从未调用 | [PDF](papers/I001.pdf) · [核验](checks/I001.py) |
| I004 | [CASteer: Cross-Attention Steering for Controllable Concept Erasure](reports/I004.md) | 式 (2) 下方的归一化分母多了平方，式 (5) 因而不保证保长 | [PDF](papers/I004.pdf) · [核验](checks/I004.py) |
| I019 | [TyphoonMLA: A Mixed Naive-Absorb MLA Kernel For Shared Prefix](reports/I019.md) | 小批次吞吐量反例限定了“所有批次都领先”的说法 | [PDF](papers/I019.pdf) · [核验](checks/I019.py) |
| I049 | [Grounding-IQA: Grounding Multimodal Language Model for Image Quality Assessment](reports/I049.md) | 补充材料表 3 的 Manga109 最高分与同页文字不符 | [PDF](papers/I049.pdf) · [核验](checks/I049.py) |
| I056 | [Beyond Speedup - Utilizing KV Cache for Sampling and Reasoning](reports/I056.md) | 快慢思考切换器的输入有两种不等价的汇总方式 | [PDF](papers/I056.pdf) · [核验](checks/I056.py) |
| I062 | [Scaling Up, Speeding Up: A Benchmark of Speculative Decoding for Efficient LLM Test-Time Scaling](reports/I062.md) | 图 3(a) 在匹配长度 11 处约为 6.30，正文写成超过 9 | [PDF](papers/I062.pdf) · [核验](checks/I062.py) |
| I092 | [EVLP: Learning Unified Embodied Vision-Language Planner with Reinforced Supervised Fine-Tuning](reports/I092.md) | 总损失在式 (5) 和算法 2 中相差一个负号 | [PDF](papers/I092.pdf) · [核验](checks/I092.py) |
| I112 | [K2-Agent: Co-Evolving Know-What and Know-How for Hierarchical Mobile Device Control](reports/I112.md) | 表 8 两个基线的成功率与 116 行逐项结果不符 | [PDF](papers/I112.pdf) · [核验](checks/I112.py) |
| I133 | [Interference-Isolated Elastic Weight Consolidation and Knowledge Calibration for Incremental Object Detection](reports/I133.md) | 表 6 的四组分数合成 41.45，表中总分为 44.4 | [PDF](papers/I133.pdf) · [核验](checks/I133.py) |
| I137 | [Expertise Can Be Helpful for Reinforcement Learning-based Macro Placement](reports/I137.md) | 表 3 的平均名次与六个设计的完整排名不符 | [PDF](papers/I137.pdf) · [核验](checks/I137.py) |
| IX8C88392F8 | [LearNAT: Learning NL2SQL with AST-guided Task Decomposition  for Large Language Models](reports/IX8C88392F8.md) | 示例问的是 15 至 17 岁，答案却使用 5 至 17 岁的入学人数 | [PDF](papers/IX8C88392F8.pdf) · [核验](checks/IX8C88392F8.py) |
| IXF930C6E12 | [FlashDLM: Accelerating Diffusion Language Model Inference via Efficient KV Caching and Guided Diffusion](reports/IXF930C6E12.md) | 正文把 PiQA 的 34.1 倍加速写到了数学题上 | [PDF](papers/IXF930C6E12.pdf) · [核验](checks/IXF930C6E12.py) |

## III · 标注、引文或排印问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I044 | [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](reports/I044.md) | 表 1 和表 2 有五处区间端点排布相反，表 5 写错了方法名 | [PDF](papers/I044.pdf) · [核验](checks/I044.py) |
| I065 | [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](reports/I065.md) | 表 11 的标题多列了一个比较对象 SWE-Bench | [PDF](papers/I065.pdf) · [核验](checks/I065.py) |
| I096 | [Contextual Causal Bayesian Optimisation](reports/I096.md) | 附录把 27 个可干预变量又称为纯上下文变量 | [PDF](papers/I096.pdf) · [核验](checks/I096.py) |
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | 表 8 把较低的 F1 标成最佳 | [PDF](papers/I131.pdf) · [核验](checks/I131.py) |
| I139 | [Bird's-eye-view Informed Reasoning Driver](reports/I139.md) | 首页机构编号 3 重复，作者上标 4 找不到对应项 | [PDF](papers/I139.pdf) · [核验](checks/I139.py) |
