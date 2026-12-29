# CVPR 2026 主会华为署名论文复核

[English index](index.en.md) · [离线阅读器](index.html) · [复算说明](VERIFY.md) · [来源清单](sources.csv) · [文件指纹](SHA256SUMS.txt)

2026 年 12 月 29 日复核。下载本目录后打开 `index.html` 可离线检索。

**44 篇，原文共 467 页。** 点击问题标题可看中英报告、原文摘图和复算依据。每篇按证据充分且影响最大的一项计一次。所列问题仅针对文中具体内容，不据此判断动机或认定学术不端。

收录的是带 CVF 水印的公开版 PDF，取自[固定版本镜像](https://huggingface.co/datasets/GenAI4ELab/papercli-papers-cvpr/tree/b6e65dc8b20055e11a79b71c4a62c8e63e74bbe6/pdfs/cvpr/2026)。逐篇核对了首页署名和出版方提交的 DOI 记录。未能与 CVF 官网或 IEEE Xplore 文件逐字节比对。页码按随附 PDF 从 1 起算。

一级 0 篇，二级 33 篇，三级 11 篇。一级须改写或限定主要结论，二级影响局部比较或实验说明，三级只涉及标注或引文。证据不足的不收录。

## 二级 · 局部实质问题 · 33

| 编号 | 问题报告与论文 | 原件 |
|---|---|---|
| C003 | [OptimusVLA 的 CALVIN 平均长度与完成率不符](reports/C003.md)<br>Global Prior Meets Local Consistency: Dual-Memory Augmented Vision-Language-Action Model for Efficient Robotic Manipulation | [PDF](papers/C003.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03277) |
| C005 | [Off The Grid 的三档图像块合计 105%](reports/C005.md)<br>Off The Grid: Detection of Primitives for Feed-Forward 3D Gaussian Splatting | [PDF](papers/C005.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01098) |
| C007 | [DREAM 将 Nougat 的参数量写成 250B，影响最小模型的判断](reports/C007.md)<br>DREAM: Document Recognition with Explicit Adaptive Memory | [PDF](papers/C007.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00257) |
| C010 | [SpaceMind 路线规划落后四个对照，SPBench 总分也与公式不符](reports/C010.md)<br>SpaceMind: Camera-Guided Modality Fusion for Spatial Reasoning in Vision-Language Models | [PDF](papers/C010.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01569) |
| C011 | [Fast Spatial Tracking 表中 CoTracker 的平均 AJ 超过三个分项](reports/C011.md)<br>Fast Spatial Tracking with Visual Geometry Transformer | [PDF](papers/C011.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00043) |
| C016 | [ParaUni 表中三项 GenEval 对照总分与六类得分不符](reports/C016.md)<br>ParaUni: Enhance Generation in Unified Multimodal Model with Reinforcement-driven Hierarchical Parallel Information Interaction | [PDF](papers/C016.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03900) |
| C019 | [P² 的三种小模型按同一算法平均提高 18.36 个百分点](reports/C019.md)<br>Don’t Show Pixels, Show Cues: Unlocking Visual Tool Reasoning in Language Models via Perception Programs | [PDF](papers/C019.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00485) |
| C020 | [VideoWeaver 把 MEt3R 标为越大越好，与所引定义相反](reports/C020.md)<br>VideoWeaver: Multimodal Multi-View Video-to-Video Transfer for Embodied Agents | [PDF](papers/C020.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02763) |
| C021 | [CARE 两表中的同名基线相差 23.68 个百分点](reports/C021.md)<br>Diagnosing and Repairing Unsafe Channels in Vision-Language Models via Causal Discovery and Dual-Modal Safety Subspace Projection | [PDF](papers/C021.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02956) |
| C022 | [VRGA 在 MMStar 的四个模型上都增加了无关度](reports/C022.md)<br>Deeper Thought, Weaker Aim: Understanding and Mitigating Perceptual Impairment during Reasoning in Multimodal Large Language Models | [PDF](papers/C022.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01127) |
| C027 | [CogniEdit 的消融排序与四项均值相反](reports/C027.md)<br>CogniEdit: Dense Gradient Flow Optimization for Fine-Grained Image Editing | [PDF](papers/C027.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00113) |
| C032 | [OmniVTG 的 TVGBench 首列有两个值](reports/C032.md)<br>OmniVTG: A Large-Scale Dataset and Training Paradigm for Open-World Video Temporal Grounding | [PDF](papers/C032.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02297) |
| C033 | [ColorTrigger 的回溯均分与三项明细不符，准确率曲线也有回落](reports/C033.md)<br>Color When It Counts: Grayscale-Guided Online Triggering for Always-On Streaming Video Sensing | [PDF](papers/C033.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00916) |
| C034 | [EAGLE 对最强基线的提升为 18.56%，正文写成 19.3%](reports/C034.md)<br>Where MLLMs Attend and What They Rely On: Explaining Autoregressive Token Generation | [PDF](papers/C034.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01591) |
| C037 | [SLARM 的动态区域 PSNR 增幅没有超过 1.5 dB](reports/C037.md)<br>SLARM: Streaming and Language-Aligned Reconstruction Model for Dynamic Scenes | [PDF](papers/C037.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02707) |
| C038 | [PSR 的位置对齐领先幅度被放大十倍](reports/C038.md)<br>PSR: Scaling Multi-Subject Personalized Image Generation with Pairwise Subject-Consistency Rewards | [PDF](papers/C038.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01378) |
| C040 | [VisionDirector 的两千条指令平均有 14.626 个目标，低于摘要所说的 18 至 22 个](reports/C040.md)<br>VisionDirector: Vision-Language Guided Closed-Loop Refinement for Generative Image Synthesis | [PDF](papers/C040.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00862) |
| C041 | [DocSeeker 图中 70.1 到 86.0 的提升为 22.68%，标注为 37%](reports/C041.md)<br>DocSeeker: Structured Visual Reasoning with Evidence Grounding for Long Document Understanding | [PDF](papers/C041.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03834) |
| C042 | [HATS 两张表中有 11 个相对差不能按本列复算](reports/C042.md)<br>HATS: Hardness-Aware Trajectory Synthesis for GUI Agents | [PDF](papers/C042.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02564) |
| C044 | [TimeRipple 的理论加速比比较引用了相邻列的两个数](reports/C044.md)<br>TimeRipple: Accelerating vDiTs by Understanding the Spatio-Temporal Correlations in Latent Space | [PDF](papers/C044.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02396) |
| C045 | [LongVideo-R1 把约 3.3 万个训练样本称为 3.3 万条轨迹](reports/C045.md)<br>LongVideo-R1: Smart Navigation for Low-cost Long Video Understanding | [PDF](papers/C045.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03774) |
| C052 | [FAN 的任务最大增益为 9.3 个百分点，正文给出 7.2](reports/C052.md)<br>Boosting Vision-Language-Action Finetuning with Feasible Action Neighborhood Prior | [PDF](papers/C052.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02609) |
| C055 | [DLWM 的 IoU 和 mIoU 表头与正文顺序相反](reports/C055.md)<br>DLWM: Dual Latent World Models enable Holistic Gaussian-centric Pre-training in Autonomous Driving | [PDF](papers/C055.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03703) |
| C058 | [VES-RFT 的 Qwen 基线平均 F1 低于全部三个分项](reports/C058.md)<br>VES-RFT: Rewarding Visual Evidence Sensitivity to Mitigate Hallucinations in Large Vision–Language Models | [PDF](papers/C058.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00392) |
| C059 | [GenieDrive 的重建 IoU 低于两项对照](reports/C059.md)<br>GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation | [PDF](papers/C059.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03329) |
| C060 | [HP-Edit 八类任务中六类单独第一，一类并列，一类第二](reports/C060.md)<br>HP-Edit: A Human-Preference Post-Training Framework for Image Editing | [PDF](papers/C060.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.04018) |
| C062 | [CGL 同一任务顺序的 SFT+Replay 轨迹准确率相差 3 个百分点](reports/C062.md)<br>CGL: Advancing Continual GUI Learning via Reinforcement Fine-Tuning | [PDF](papers/C062.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01421) |
| C063 | [GETok 所称 4.5 的增益比较了不同测试列](reports/C063.md)<br>Grounding Everything in Tokens for Multimodal Large Language Models | [PDF](papers/C063.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03837) |
| C064 | [WPT 的模仿奖励对轨迹误差是改善还是恶化，表格和正文给出相反方向](reports/C064.md)<br>WPT: World-to-Policy Transfer via Online World Model Distillation | [PDF](papers/C064.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01665) |
| C065 | [GeodesicNVS 的结构相似度提高，CLIP 相似度却下降](reports/C065.md)<br>GeodesicNVS: Probability Density Geodesic Flow Matching for Novel View Synthesis | [PDF](papers/C065.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03757) |
| C070 | [CREval 图中数量合计多出五项，引言的第二名也与总表不符](reports/C070.md)<br>CREval: An Automated Interpretable Evaluation for Creative Image Manipulation under Complex Instructions | [PDF](papers/C070.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00846) |
| C071 | [AnchorSplat 的近二十倍数量差只适用于 AnySplat](reports/C071.md)<br>AnchorSplat: Feed-Forward 3D Gaussian Splatting With 3D Geometric Priors | [PDF](papers/C071.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01766) |
| C073 | [PairFormer 在八个数据集上有五项第一，正文称六项](reports/C073.md)<br>Matching Every Pair to Track Every Point: PairFormer for All-Pairs Tracking and Video Trajectory Fields | [PDF](papers/C073.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03282) |

## 三级 · 引文、标签或排印 · 11

| 编号 | 问题报告与论文 | 原件 |
|---|---|---|
| C002 | [FreqSIC 把五种消融变体写成四种](reports/C002.md)<br>FreqSIC: Frequency-aware Stereo Image Compression with Bi-directional Checkerboard Context Model | [PDF](papers/C002.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01809) |
| C009 | [HiconAgent 括号中的算式得不到 2.47 倍](reports/C009.md)<br>HiconAgent: History Context-aware Policy Optimization for GUI Agents | [PDF](papers/C009.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01217) |
| C012 | [SCAR 的作者上标 2 在单位栏中找不到对应编号](reports/C012.md)<br>Open-world Hand-Object Interaction Video Generation Based on Structure and Contact-aware Representation | [PDF](papers/C012.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01497) |
| C024 | [AgenticVS 正文把 SumMe 的对照分数用于 TVSum](reports/C024.md)<br>Agentic Video Summarization via Self-Reflecting Multimodal Understanding | [PDF](papers/C024.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03775) |
| C029 | [SimFusion 所引的纯文本 FD 值在表 1 中找不到](reports/C029.md)<br>Text–Image Conditioned 3D Generation | [PDF](papers/C029.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00064) |
| C036 | [ReaGEN 表 2 的一处增幅应为 3.8 个百分点](reports/C036.md)<br>ReaGEN: Adaptive Generation of Structured Chains-of-Thought for Efficient Multimodal Reasoning | [PDF](papers/C036.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03127) |
| C039 | [Interact2Ar 的峰值加加速度箭头与平滑度比较相反](reports/C039.md)<br>Interact2Ar: Full-Body Human-Human Interaction Generation via Autoregressive Diffusion Models | [PDF](papers/C039.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02198) |
| C049 | [Reliev3R 图 4 把 ScanNet++ 指向了 ScanNet 的文献](reports/C049.md)<br>Reliev3R: Relieving Feed-forward 3D Reconstruction from Multi-View Geometric Annotations | [PDF](papers/C049.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.02039) |
| C061 | [VideoRealBench 把表 10 的 EvalCrafter 写成 VideoCrafter](reports/C061.md)<br>VideoRealBench: A Chain-of-Thought Realism Evaluation Benchmark for Generated Human-Centric Videos | [PDF](papers/C061.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.01732) |
| C066 | [MambaSIC 两种熵模型的 V6、V7 编号对调](reports/C066.md)<br>MambaSIC: Mamba-based Stereo Image Compression with Bi-directional Multi-reference Entropy Model | [PDF](papers/C066.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.00498) |
| C075 | [CADC 的 KID 引文指向另一项超分辨率研究](reports/C075.md)<br>CADC: Content Adaptive Diffusion-Based Generative Image Compression | [PDF](papers/C075.pdf) · [DOI](https://doi.org/10.1109/cvpr54509.2026.03072) |
