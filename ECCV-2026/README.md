# ECCV 2026 · 华为署名论文逐篇复核

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

此批共收录 **11 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 0 |
| II · 局部实质问题 | 10 |
| III · 标注、引文或排印问题 | 1 |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| E002 | [RiO-DETR: DETR for Real-time Oriented Object Detection](reports/E002.md) | 表 1 两个基线的 AP50 与 15 类均值不符 | [PDF](papers/E002.pdf) · [核验](checks/E002.py) |
| E006 | [BATQuant: Outlier-Resilient MXFP4 Quantization via Learnable Block-wise Optimization](reports/E006.md) | 表 3 有三行 Avg. 超出五项等权平均的舍入范围 | [PDF](papers/E006.pdf) · [核验](checks/E006.py) |
| E008 | [EquiSteer: Cross-Attention Steering Towards a Fairer Text-Guided Image Generation](reports/E008.md) | 表 1 中 TEI 的平均绝对偏差与八项职业比例不符 | [PDF](papers/E008.pdf) · [核验](checks/E008.py) |
| E009 | [Fourier Compressor: Frequency-Domain Visual Token Compression for Vision-Language Models](reports/E009.md) | 式（13）缺少式（2）按频率区分的归一化因子 | [PDF](papers/E009.pdf) · [核验](checks/E009.py) |
| E011 | [GuideMe: Multi-Domain Task Guidance and Intervention in Streaming Video](reports/E011.md) | 表 2 的 Doubao-Seed-1.8 四类响应合计仅 93.9% | [PDF](papers/E011.pdf) · [核验](checks/E011.py) |
| E017 | [Unlocking Complex Image Editing via Natively Interleaved Visual Textual CoT with Deep Confidence Reasoning](reports/E017.md) | 图 5 的横轴是耗时，正文却按输出词元数解读 | [PDF](papers/E017.pdf) · [核验](checks/E017.py) |
| E025 | [RUTaL: Residual Upcycling with Task Ladder for Efficient Multi-Task Learning](reports/E025.md) | 表 1 的多任务全量微调增益与四项成绩不符 | [PDF](papers/E025.pdf) · [核验](checks/E025.py) |
| E028 | [DARL: Efficient Document-to-Markup Generation via Look-Ahead Diffusion Trajectory Sampling](reports/E028.md) | 表 2 的八项分类中，DARL 仅三项高于正文选用的自回归基线 | [PDF](papers/E028.pdf) · [核验](checks/E028.py) |
| E035 | [Stabilizing Ultra-Low-Bit Quantization of Multimodal LLMs via Global Bit Allocation](reports/E035.md) | 表 3 的均分颠倒两项基线的次序，影响所报 15.5 的增益 | [PDF](papers/E035.pdf) · [核验](checks/E035.py) |
| E036 | [TRINITY: A Multi-Perspective Benchmark for Personal-Style Video Highlight Detection](reports/E036.md) | 表 5 的 D2 平均值与三个视角的分数不符 | [PDF](papers/E036.pdf) · [核验](checks/E036.py) |

## III · 标注、引文或排印问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| E004 | [Control-DINO: Feature Space Conditioning for Controllable Image-to-Video Diffusion](reports/E004.md) | 讨论段指向表 3，但表中没有分指导强度的结果 | [PDF](papers/E004.pdf) · [核验](checks/E004.py) |
