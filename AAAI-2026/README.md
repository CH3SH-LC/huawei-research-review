# AAAI 2026 · 华为署名论文逐篇复核

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

此批共收录 **8 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 0 |
| II · 局部实质问题 | 8 |
| III · 标注、引文或排印问题 | 0 |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| A020 | [Dereflection Any Image with Diffusion Priors and Diversified Data](reports/A020.md) | 同一组 400 对测试图像对应两个场景数 | [PDF](papers/A020.pdf) · [核验](checks/A020.py) |
| A022 | [GenVidBench: A 6-Million Benchmark for AI-Generated Video Detection](reports/A022.md) | 两张表的汇总分都无法用同一组非负权重还原 | [PDF](papers/A022.pdf) · [核验](checks/A022.py) |
| A025 | [Drive-R1: Bridging Reasoning and Planning in VLMs for Autonomous Driving with Reinforcement Learning](reports/A025.md) | 24 次采样的碰撞指标在同一页有两个数值 | [PDF](papers/A025.pdf) · [核验](checks/A025.py) |
| A029 | [Goal-Oriented Time-Series Forecasting: Foundation Framework Design](reports/A029.md) | 表 1 有三处改进率与同组最低误差不符，八处粗体指向了较高的误差 | [PDF](papers/A029.pdf) · [核验](checks/A029.py) |
| A033 | [ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](reports/A033.md) | 同一句给出的两项令牌用量相除约为 273 倍，文中写作 250 倍 | [PDF](papers/A033.pdf) · [核验](checks/A033.py) |
| A034 | [YOLO-IOD: Towards Real Time Incremental Object Detection](reports/A034.md) | 表 1 的 GCD 与联合训练基线相差 10.5 点，表中写成 8.5 点 | [PDF](papers/A034.pdf) · [核验](checks/A034.py) |
| A036 | [EoH-S: Evolution of Heuristic Set Using LLMs for Automated Heuristic Design](reports/A036.md) | 表 2 不支持各规模最优性差距均缩小 50% 至 60% | [PDF](papers/A036.pdf) · [核验](checks/A036.py) |
| A037 | [A2Flow: Automating Agentic Workflow Generation via Self-Adaptive Abstraction Operators](reports/A037.md) | 把 HumanEval 列为唯一例外，与表 1 的六项排名不符 | [PDF](papers/A037.pdf) · [核验](checks/A037.py) |
