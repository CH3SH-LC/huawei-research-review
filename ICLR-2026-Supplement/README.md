# ICLR 2026 · 华为署名论文逐篇复核（补查）

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

原 132 份报告中，首轮复核保留了 [90 篇](../ICLR-2026/README.md)。本目录另列 14 篇。原先的疑点仍未证实，这些论文有其他可核实的问题。原 132 篇现有 104 篇收录，其中一级 5 篇、二级 85 篇、三级 14 篇。本目录还收录首轮 132 篇以外的补查稿。

[原编号 94 → I006](reports/I006.md) | [原编号 109 → I023](reports/I023.md) | [原编号 220 → I065](reports/I065.md) | [原编号 232 → I056](reports/I056.md) | [原编号 233 → I057](reports/I057.md) | [原编号 244 → I001](reports/I001.md) | [原编号 245 → I108](reports/I108.md) | [原编号 246 → I046](reports/I046.md) | [原编号 265 → I051](reports/I051.md) | [原编号 295 → I048](reports/I048.md) | [原编号 306 → I003](reports/I003.md) | [原编号 346 → I044](reports/I044.md) | [原编号 364 → I110](reports/I110.md) | [原编号 1060 → I018](reports/I018.md)

此批共收录 **28 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 2 |
| II · 局部实质问题 | 14 |
| III · 标注、引文或排印问题 | 12 |

## I · 主要结论须修正或补充条件

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I023 | [ATTS: Asynchronous Test-Time Scaling via Conformal Prediction](reports/I023.md) | 按式 (13) 和 (15) 构造的候选集，真值覆盖率可以低于定理 1 的保证 | [PDF](papers/I023.pdf) · [核验](checks/I023.py) |
| I050 | [Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning](reports/I050.md) | 定理 4.2 的证明漏掉散度项，两个上界也推不出两项互信息同时最大化 | [PDF](papers/I050.pdf) · [核验](checks/I050.py) |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I001 | [UIS-Digger: Towards Comprehensive Research Agent Systems for Real-world Unindexed Information Seeking](reports/I001.md) | 图 4 记录了训练前的 crawl 调用，正文却称从未调用 | [PDF](papers/I001.pdf) · [核验](checks/I001.py) |
| I004 | [CASteer: Cross-Attention Steering for Controllable Concept Erasure](reports/I004.md) | 式 (2) 下方的归一化分母多了平方，式 (5) 因而不保证保长 | [PDF](papers/I004.pdf) · [核验](checks/I004.py) |
| I006 | [CoRA: Boosting Time Series Foundation Models for Multivariate Forecasting through Correlation-aware Adapter](reports/I006.md) | 定理 2 的绝对误差等式右端可能为负，证明中的截断误差也可随阶数增大 | [PDF](papers/I006.pdf) · [核验](checks/I006.py) |
| I019 | [TyphoonMLA: A Mixed Naive-Absorb MLA Kernel For Shared Prefix](reports/I019.md) | 小批次吞吐量反例限定了“所有批次都领先”的说法 | [PDF](papers/I019.pdf) · [核验](checks/I019.py) |
| I049 | [Grounding-IQA: Grounding Multimodal Language Model for Image Quality Assessment](reports/I049.md) | 补充材料表 3 的 Manga109 最高分与同页文字不符 | [PDF](papers/I049.pdf) · [核验](checks/I049.py) |
| I056 | [Beyond Speedup - Utilizing KV Cache for Sampling and Reasoning](reports/I056.md) | 快慢思考切换器的输入有两种不等价的汇总方式 | [PDF](papers/I056.pdf) · [核验](checks/I056.py) |
| I057 | [OCR-Reasoning Benchmark: Unveiling the True Capabilities of MLLMs in Complex Text-Rich Image Reasoning](reports/I057.md) | 六类占比逐项取整后至少需要 1,070 道题，超过公布的 1,069 题 | [PDF](papers/I057.pdf) · [核验](checks/I057.py) |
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
| I003 | [Multimodal LLM-assisted Evolutionary Search for Programmatic Control Policies](reports/I003.md) | 表 1 的说明称报告测试最佳成绩和标准误，两项测试却都只列均值 | [PDF](papers/I003.pdf) · [核验](checks/I003.py) |
| I018 | [CollectiveKV: Decoupling and Sharing Collaborative Information in Sequential Recommendation](reports/I018.md) | 同一段延迟分析将索引操作的维度从 g 换成了 c | [PDF](papers/I018.pdf) · [核验](checks/I018.py) |
| I044 | [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](reports/I044.md) | 表 1 和表 2 有五处区间端点排布相反，表 5 写错了方法名 | [PDF](papers/I044.pdf) · [核验](checks/I044.py) |
| I046 | [ToolACE-MT: Non-Autoregressive Generation for Agentic Multi-Turn Interaction](reports/I046.md) | 表 6 的最终选择栏漏写字母，首页还有一位作者未标机构序号 | [PDF](papers/I046.pdf) · [核验](checks/I046.py) |
| I048 | [One Demo Is All It Takes: Planning Domain Derivation with LLMs from A Single Demonstration](reports/I048.md) | 表 6 两列都标为 o1-TAMP，附录 B.21 另将骨干模型对比指向表 8 | [PDF](papers/I048.pdf) · [核验](checks/I048.py) |
| I051 | [BLADE: Block-Sparse Attention Meets Step Distillation for Efficient Video Generation](reports/I051.md) | 表 5 将小数表示的稀疏率标成百分数 | [PDF](papers/I051.pdf) · [核验](checks/I051.py) |
| I065 | [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](reports/I065.md) | 表 11 的标题多列了一个比较对象 SWE-Bench | [PDF](papers/I065.pdf) · [核验](checks/I065.py) |
| I096 | [Contextual Causal Bayesian Optimisation](reports/I096.md) | 附录把 27 个可干预变量又称为纯上下文变量 | [PDF](papers/I096.pdf) · [核验](checks/I096.py) |
| I108 | [CHROMA: Consistent Harmonization of Multi-View Appearance via Bilateral Grid Prediction](reports/I108.md) | 图 2 与同页正文用 N 表示不同的帧数 | [PDF](papers/I108.pdf) · [核验](checks/I108.py) |
| I110 | [Reasoning-Aligned Perception Decoupling for Scalable Multi-modal Reasoning](reports/I110.md) | 表 10、11 和 13 把正文定义的 GRPO 写成 GPRO | [PDF](papers/I110.pdf) · [核验](checks/I110.py) |
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | 表 8 把较低的 F1 标成最佳 | [PDF](papers/I131.pdf) · [核验](checks/I131.py) |
| I139 | [Bird's-eye-view Informed Reasoning Driver](reports/I139.md) | 首页机构编号 3 重复，作者上标 4 找不到对应项 | [PDF](papers/I139.pdf) · [核验](checks/I139.py) |
