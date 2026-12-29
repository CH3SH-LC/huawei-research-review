# ECCV 2026 · 华为署名论文逐篇复核

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

此批共收录 **35 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 1 |
| II · 局部实质问题 | 27 |
| III · 标注、引文或排印问题 | 7 |

## I · 主要结论须修正或补充条件

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| E062 | [Gradient sparsity regularization for training unlearning-compatible models](reports/E062.md) | 按论文定义重算，8 组比较方向反转，表 1 不再支持全部基线均改善 | [PDF](papers/E062.pdf) · [核验](checks/E062.py) |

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
| E047 | [S-VAM: Shortcut Video-Action Model by Self-Distilling Geometric and Semantic Foresight](reports/E047.md) | MetaWorld 表 2 的五个基线均值与所列 50 项任务不合 | [PDF](papers/E047.pdf) · [核验](checks/E047.py) |
| E048 | [Unified Panoramic–Gaussian Representation for Monocular 4D Scene Synthesis](reports/E048.md) | 全景扩展只弥补了约三分之一的 uPSNR 差距 | [PDF](papers/E048.pdf) · [核验](checks/E048.py) |
| E049 | [Global-Local Dual Perception for MLLMs in High-Resolution Text-Rich Image Translation](reports/E049.md) | 两种训练方式的 COMET 均分差超出分项范围，表 3 也不支持 141.0% 的增幅 | [PDF](papers/E049.pdf) · [核验](checks/E049.py) |
| E050 | [SyncLoop: A Multimodal Dual-Loop Framework for Self-Improving Mathematical Reasoning](reports/E050.md) | 第二轮从初始模型训练的成绩高于两种热启动，正文把比较方向写反 | [PDF](papers/E050.pdf) · [核验](checks/E050.py) |
| E051 | [Bridging Visual Representation and Reinforcement Learning from Verifiable Rewards in Large Vision-Language Models](reports/E051.md) | 图 7 与正文给出了相反的每步耗时变化方向 | [PDF](papers/E051.pdf) · [核验](checks/E051.py) |
| E055 | [DreamCAD: Scaling Multi-modal CAD Generation using Differentiable Parametric Surfaces](reports/E055.md) | 表 2 两项倒角距离的降幅与结果段落不符 | [PDF](papers/E055.pdf) · [核验](checks/E055.py) |
| E057 | [SA-ResGS: Self-Augmented Residual 3D Gaussian Splatting for Next Best View Selection](reports/E057.md) | 同一项 AUSE 结果在正文和图 7 中对应两种选视方式 | [PDF](papers/E057.pdf) · [核验](checks/E057.py) |
| E059 | [PASTEL: Panoramic Alignment for Monocular 4D Scene Reconstruction](reports/E059.md) | 表 1 中 PASTEL 的全图 SSIM 低于 USPLAT4D | [PDF](papers/E059.pdf) · [核验](checks/E059.py) |
| E065 | [LatSearch: Latent Reward-Guided Search for Faster Inference-Time Scaling in Video Diffusion](reports/E065.md) | 表 4 中的 0.42 分对应偏好损失，正文却将其归给搜索策略 | [PDF](papers/E065.pdf) · [核验](checks/E065.py) |
| E068 | [Color Pass-Through via Camera-Display Coupling](reports/E068.md) | 颜色校正矩阵的标注维数与式 (2)、(9)、(11) 的矩阵乘法不相容 | [PDF](papers/E068.pdf) · [核验](checks/E068.py) |
| E071 | [AnE: Pushing the Reasoning Frontier of Multimodal LLMs via Anchor Evolution](reports/E071.md) | 引言列举的 MathVision 成绩在表 1 排第二 | [PDF](papers/E071.pdf) · [核验](checks/E071.py) |
| E073 | [Illuminating Unified Multimodal Model for Free-form Interleaved Text-Image Generation](reports/E073.md) | 表 1 把 CoMM-Minigpt-5 的均分列入第一项，八项分数随之错位 | [PDF](papers/E073.pdf) · [核验](checks/E073.py) |
| E075 | [EchoVLA: Robotic Vision-Language-Action Model with Synergistic Declarative Memory for Mobile Manipulation](reports/E075.md) | 按每项 20 次试验，表 5 的 0.03 无法由成功次数算出 | [PDF](papers/E075.pdf) · [核验](checks/E075.py) |
| E078 | [SRUM: Fine-Grained Self-Rewarding for Unified Multimodal Models](reports/E078.md) | 3D Spatial 未超过表中最高分，摘要中的总体增幅跨越两种推理模式 | [PDF](papers/E078.pdf) · [核验](checks/E078.py) |
| E079 | [Cross-Resolution Distribution Matching for Diffusion Distillation](reports/E079.md) | 表 1 中 YOSO 的 HPS 均值与四个分项不符 | [PDF](papers/E079.pdf) · [核验](checks/E079.py) |
| E081 | [LESV: Language Embedded Sparse Voxel Fusion for Open-Vocabulary 3D Scene Understanding](reports/E081.md) | ramen 场景的两项 mIoU 与表 2 不符，19 类任务的领先幅度也须注明对手 | [PDF](papers/E081.pdf) · [核验](checks/E081.py) |
| EX2349 | [Confidence-Based Mesh Extraction from 3D Gaussians](reports/EX2349.md) | ScanNet++ 六个场景中有一个由 RaDe-GS 领先 | [PDF](papers/EX2349.pdf) · [核验](checks/EX2349.py) |

## III · 标注、引文或排印问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| E004 | [Control-DINO: Feature Space Conditioning for Controllable Image-to-Video Diffusion](reports/E004.md) | 讨论段指向表 3，但表中没有分指导强度的结果 | [PDF](papers/E004.pdf) · [核验](checks/E004.py) |
| E043 | [X-Stream: Exploring MLLMs as Multiplexers for Multi-Stream Understanding](reports/E043.md) | 多流能力、流数量和音频分析中的图表编号错位 | [PDF](papers/E043.pdf) · [核验](checks/E043.py) |
| E053 | [TriMotion: Modality-Agnostic Camera Control for Video Generation](reports/E053.md) | 表 1 的视频转视频分组把 CamCloneMaster 指向另一篇论文 | [PDF](papers/E053.pdf) · [核验](checks/E053.py) |
| E066 | [CORE-V: Chain-Of-thought REasoning for Image Editing with Visual Interaction](reports/E066.md) | Depth Pro 的引文编号仍是问号 | [PDF](papers/E066.pdf) · [核验](checks/E066.py) |
| E072 | [Your Data Manifold is Secretly a Reward Model: Shell-LCC for Text-to-Video Generation](reports/E072.md) | 仅用重建损失的结果在表 1 倒数第二行，正文指向末行 | [PDF](papers/E072.pdf) · [核验](checks/E072.py) |
| E074 | [InstanceControl: Controllable Complex Image Generation without Instance Labeling](reports/E074.md) | 两张对比表把 CreatiLayout 指向了 CreatiDesign | [PDF](papers/E074.pdf) · [核验](checks/E074.py) |
| E080 | [SEM-ROVER: Semantic Voxel-Guided Diffusion for Large-Scale Driving Scene Generation](reports/E080.md) | GEN3C、Waymo 和 PandaSet 的引文信息与出版记录不符 | [PDF](papers/E080.pdf) · [核验](checks/E080.py) |
