# ICML 2026 华为署名论文复核

[English index](index.en.md) · [离线检索](index.html) · [仓库首页](../README.md) · [核验说明](VERIFY.md) · [问题清单](confirmed.csv) · [学术讨论](discussions.csv) · [题录与来源](sources.csv)

2026-12-29 复核，**78 篇确认有问题，另列 2 篇学术讨论**。均以 [PMLR 第 306 卷](https://proceedings.mlr.press/v306/)收录的主会定稿为准。点击问题标题查看双语报告、首页署名、证据页与结论边界。收录 80 份完整 PDF，共 1,893 页。u65 仅核第 6 页表 1 题注末句。

一级中，223、489、995 给出对定理或引理的反例，379 指出下界证明缺少条件。370、371 回应作者明确提出但未证明的假说或猜想，独立列作学术讨论，不定级、不计入问题论文。理论论证中的问题不能直接否定实验表现。本复核不推断动机或学术不端。

[一级 4](#tier1) · [二级 64](#tier2) · [三级 10](#tier3) · [学术讨论 2](#discussion) · [纳入与分级](#criteria)

<a id="tier1"></a>

## 一级 · 主要理论命题或其证明需要限定

| 编号 | 论文与问题报告 | 原件 |
|---:|---|---|
| 223 | **[FlatLand 定理 4.1 的反例，曲率不同的两条路径可以同时零失真](reports/223.md#zh)**<br>FlatLand: Personalized Graph Federated Learning via Tailored Lorentz Space | [PDF](papers/223.pdf) |
| 379 | **[定理 2.8 的块稀疏下界证明缺少选块数和块长限制](reports/379.md#zh)**<br>A Provable Expressiveness Hierarchy in Hybrid Linear-Full Attention | [PDF](papers/379.pdf) |
| 489 | **[LoRA 定理 3.3 中，非等角矩阵也能取到等号](reports/489.md#zh)**<br>Towards Understanding the Dynamics of Low-Rank Adaptation | [PDF](papers/489.pdf) |
| 995 | **[ParetoPO 的两个期望回报都上升，批目标却可以下降](reports/995.md#zh)**<br>Towards Pareto-Optimal Tool-Integrated Agents with Pareto Ranking Policy Optimization | [PDF](papers/995.pdf) |

<a id="tier2"></a>

## 二级 · 局部的计算、对照、定义或复现问题

| 编号 | 论文与问题报告 | 原件 |
|---:|---|---|
| 35 | **[VELR 表 2 把图像质量下降 1.87 分标成提高 0.53 分](reports/35.md#zh)**<br>VELR: Efficient Video Reward Feedback via Ensemble Latent Reward Models | [PDF](papers/35.pdf) |
| 142 | **[D-ARL 对 ARLHF 是否使用重要性采样校正给出相反说明](reports/142.md#zh)**<br>D-ARL: A Distribution-Matched Asynchronous Reinforcement Learning Framework for Language Reasoning | [PDF](papers/142.pdf) |
| 143 | **[CUSUM 的计时表有八个数对应另一款模型](reports/143.md#zh)**<br>Unveiling the Entropy Dynamics of Chain-of-Thought Reasoning | [PDF](papers/143.pdf) |
| 144 | **[E²-LoRA 在 CUB-200 两项准确率上均低于 MOS](reports/144.md#zh)**<br>Energy-Structured Low-Rank Adaptation for Continual Learning | [PDF](papers/144.pdf) |
| 147 | **[POET-X 在序列长度 16,384 时低报了显存降幅](reports/147.md#zh)**<br>POET-X: Memory-efficient LLM Training by Scaling Orthogonal Transformation | [PDF](papers/147.pdf) |
| 151 | **[MIPLIB-NL 所列最大变量数与约束数之和不及一千万](reports/151.md#zh)**<br>Constructing Industrial-Scale Optimization Modeling Benchmark | [PDF](papers/151.pdf) |
| 152 | **[RePack 的 FID 在 64 轮时落后 PixelDiT，80 轮时持平](reports/152.md#zh)**<br>RePack then Refine: Efficient Diffusion Transformers with Vision Foundation Models | [PDF](papers/152.pdf) |
| 156 | **[SINQ 表 7 的词元变化量混用了均值和合计](reports/156.md#zh)**<br>SINQ: Sinkhorn-Normalized Quantization for Calibration-Free Low-Precision LLM Weights | [PDF](papers/156.pdf) |
| 157 | **[CCD 表 5 的五个平均值都等于 MBPP 单列](reports/157.md#zh)**<br>Beyond Confidence: Adaptive and Coherent Decoding for Diffusion Language Models | [PDF](papers/157.pdf) |
| 158 | **[HeadNorm 的八进程示例会触发训练脚本的整除断言](reports/158.md#zh)**<br>The Structural Origin of Attention Sink: Variance Discrepancy, Super Neurons, and Dimension Disparity | [PDF](papers/158.pdf) |
| 161 | **[TuneAhead 的分组命中率与分组规则冲突，370 次也无法还原主表](reports/161.md#zh)**<br>TuneAhead: Predicting Fine-tuning Performance Before Full Training Begins | [PDF](papers/161.pdf) |
| 163 | **[Extra-CoT 人工偏好表中 249 票对应 99.6%](reports/163.md#zh)**<br>Towards Efficient Large Language Reasoning Models via Extreme-Ratio Chain-of-Thought Compression | [PDF](papers/163.pdf) |
| 164 | **[DiNa-LRM 的两项骨干参数量与发布方标称值不符](reports/164.md#zh)**<br>Beyond VLM-Based Rewards: Diffusion-Native Latent Reward Modeling | [PDF](papers/164.pdf) |
| 165 | **[HetDP 选层示例用表 10 得到 10 + 6，用附录代码得到 8 + 8](reports/165.md#zh)**<br>Rethinking Depth Pruning for Vision Transformers: A Heterogeneity-Aware Perspective | [PDF](papers/165.pdf) |
| 166 | **[Bridge 两项增益在导言中分别多出 0.6 和 0.5 个百分点](reports/166.md#zh)**<br>Discrete Diffusion VLA: Bringing Discrete Diffusion to Action Decoding in Vision-Language-Action Policies | [PDF](papers/166.pdf) |
| 170 | **[HPO 引理 3.1 的方差分解需要额外条件](reports/170.md#zh)**<br>From Outcomes to Actions: Leveraging Hindsight for Long-Horizon Language Agent Training | [PDF](papers/170.pdf) |
| 171 | **[R2VPO 的两张十任务图只共有四项](reports/171.md#zh)**<br>Ratio-Variance Regularized Policy Optimization | [PDF](papers/171.pdf) |
| 172 | **[Opt-Verifier 的仓库示例按所列约束不可能满足需求](reports/172.md#zh)**<br>Opt-Verifier: Unleashing the Power of LLMs for Optimization Modeling via Dual-Side Verification | [PDF](papers/172.pdf) |
| 189 | **[WarmServe 式（2）给最早误差的权重是最近误差的 512 倍](reports/189.md#zh)**<br>WarmServe: Enabling One-for-Many GPU Prewarming for Multi-LLM Serving | [PDF](papers/189.pdf) |
| 190 | **[DC-Leap 的 128 窗口消融给出两组速度和准确率](reports/190.md#zh)**<br>DC-Leap: Training-Free Acceleration of dLLMs via Draft-Guided Contiguous Leaping Decoding | [PDF](papers/190.pdf) |
| 197 | **[EchoRL 表 1 的六个均分无法采用同一组任务权重](reports/197.md#zh)**<br>EchoRL: Reinforcement Learning via Rollout Echoing | [PDF](papers/197.pdf) |
| 209 | **[CKA 正则权重有两个默认值](reports/209.md#zh)**<br>Efficient Bilevel Optimization for CKA-Guided MoE Upcycling | [PDF](papers/209.pdf) |
| 222 | **[Select to Think 所列秩 16 配置还原不了两组可训练参数量](reports/222.md#zh)**<br>Select to Think: Unlocking SLM Potential with Local Sufficiency | [PDF](papers/222.pdf) |
| 224 | **[TimeRCD 的两张端到端计时表在一万步时相差 29.58 毫秒](reports/224.md#zh)**<br>Towards Foundation Models for Zero-Shot Time Series Anomaly Detection: Leveraging Synthetic Data and Relative Context Discrepancy | [PDF](papers/224.pdf) |
| 225 | **[ReMoE 表 6 中 CE-only 的 HumanEval 成绩提高了 1.22 个百分点](reports/225.md#zh)**<br>ReMoE: Boosting Expert Reuse through Router Fine-Tuning in Memory-Constrained MoE LLM Inference | [PDF](papers/225.pdf) |
| 256 | **[Hista 表 5 的 0.5B 平均增益高报了 0.2 分](reports/256.md#zh)**<br>Hista and Numca: Estimate State Value Effectively for Large Language Model Reinforcement Learning | [PDF](papers/256.pdf) |
| 258 | **[CSD 的 173 步对应约 3.33 倍步数加速](reports/258.md#zh)**<br>CSD: Content-aware Speculative Decoding for Efficient Image Generation | [PDF](papers/258.pdf) |
| 260 | **[DramaSR-LRM 给 Lost 的同一基线列了两个准确率](reports/260.md#zh)**<br>Reasoning LLM Improves Speaker Recognition in Long-form TV Dramas | [PDF](papers/260.pdf) |
| 262 | **[MidSteer 两种评审对 Dog → Cat 的基线排序相反](reports/262.md#zh)**<br>MidSteer: Optimal Affine Framework for Steering Generative Models | [PDF](papers/262.pdf) |
| 274 | **[按每秒样本数，AGoQ 的三档短序列吞吐比较全部反向](reports/274.md#zh)**<br>AGoQ: Activation and Gradient Quantization for Memory-Efficient Distributed Training of LLMs | [PDF](papers/274.pdf) |
| 301 | **[取消跨度约束后的 E-SCOT 增益应为 0.83 分](reports/301.md#zh)**<br>Entropy-aware Span-Constrained Optimal Transport for Robust Cross-Tokenizer Knowledge Distillation | [PDF](papers/301.pdf) |
| 311 | **[PhyScene3D 两行五维均分的偏差方向相反](reports/311.md#zh)**<br>PhyScene3D: Physically Consistent Interactive 3D Tabletop Scene Generation | [PDF](papers/311.pdf) |
| 312 | **[BitNet 3B 的 OBQA 分数与原表相差 34.9 分](reports/312.md#zh)**<br>Rethinking 1-bit Optimization Leveraging Pre-trained Large Language Models | [PDF](papers/312.pdf) |
| 320 | **[RSIR 把 Yelp 的 Recall@20 提升写到了 Recall@10 上](reports/320.md#zh)**<br>Can Recommender Systems Teach Themselves? A Recursive Self-Improving Framework with Fidelity Control | [PDF](papers/320.pdf) |
| 323 | **[CDKA 相对 KronA 的 HumanEval 提升应为 7.38 个百分点](reports/323.md#zh)**<br>Diving into Kronecker Adapters: Component Design Matters | [PDF](papers/323.pdf) |
| 324 | **[LearniBridge 的 0.8308 分对应 6.17 倍加速](reports/324.md#zh)**<br>LearniBridge: Learnable Calibration of Feature Caching for Diffusion Models Acceleration | [PDF](papers/324.pdf) |
| 334 | **[Self-CriTeach 三类训练样本合计比总数少两条](reports/334.md#zh)**<br>Self-CriTeach: LLM Self-Teaching and Self-Critiquing for Improving Robotic Planning via Automated Domain Generation | [PDF](papers/334.pdf) |
| 366 | **[ViewMask 的平均名次无法由六列指标按任何共同权重得到](reports/366.md#zh)**<br>ViewMask-1-to-3: Multi-View Consistent Image Generation via Multimodal Discrete Diffusion Models | [PDF](papers/366.pdf) |
| 372 | **[UniRTL 的一对面积预测指标无法由同一组预测按附录公式算出](reports/372.md#zh)**<br>UniRTL: Unifying Code and Graph for Robust RTL Representation Learning | [PDF](papers/372.pdf) |
| 378 | **[OmniFit 同一页对打分频率的默认值和准确率给出两种说法](reports/378.md#zh)**<br>OmniFit: Bridging Modalities via Layer-Adaptive Token Compression for Omnimodal Large Language Models | [PDF](papers/378.pdf) |
| 411 | **[ForceForget 的 Van Gogh 综合分低于公式允许的范围](reports/411.md#zh)**<br>ForceForget: Reinforcement Concept Removal for Enhancing Safety in Text-to-Image Models | [PDF](papers/411.pdf) |
| 414 | **[SAC-Opt 表 5 三项增益与所列基线不符](reports/414.md#zh)**<br>SAC-Opt: Semantic Anchors for Iterative Correction in Optimization Modeling | [PDF](papers/414.pdf) |
| 417 | **[StructRTL 两类节点相差 43,032 个，占比却同为 8.17%](reports/417.md#zh)**<br>Beyond Tokens: Enhancing RTL Quality Estimation via Structural Graph Learning | [PDF](papers/417.pdf) |
| 441 | **[D₃ 密度的指数符号使零点附近的积分发散](reports/441.md#zh)**<br>Optimal Self-Consistency for Efficient Reasoning with Large Language Models | [PDF](papers/441.pdf) |
| 453 | **[MA-RAG 表 14 指定的对照在两项任务中都没有拿到最高基线分](reports/453.md#zh)**<br>From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic RAG | [PDF](papers/453.pdf) |
| 477 | **[DyCon 附录的 OLS 成绩逐项等于主表的岭回归行](reports/477.md#zh)**<br>DyCon: Dynamic Reasoning Control via Evolving Difficulty Modeling | [PDF](papers/477.pdf) |
| 478 | **[VCG-Bench 的零分规则无法还原两行 CodeXQA](reports/478.md#zh)**<br>VCG-Bench: Towards A Unified Visual-Centric Benchmark for Structured Generation and Editing | [PDF](papers/478.pdf) |
| 479 | **[Multi-Task GRPO 每档训练集规模相差十倍](reports/479.md#zh)**<br>Multi-Task GRPO: Reliable LLM Reasoning Across Tasks | [PDF](papers/479.pdf) |
| 480 | **[线性探测与全量微调的均分都不能由 11 个数据集还原](reports/480.md#zh)**<br>Vision Transformer Finetuning Benefits from Non-Smooth Components | [PDF](papers/480.pdf) |
| 481 | **[Yi-6B 在同一标注条件下的保留集准确率相差 37.4 个百分点](reports/481.md#zh)**<br>Unlearning Isn’t Deletion: Investigating Reversibility of Machine Unlearning in LLMs | [PDF](papers/481.pdf) |
| 482 | **[Mantis 表 1 中 NuTime 的 UEA-27 准确率排第二](reports/482.md#zh)**<br>Mantis: Lightweight Foundation Model for Time Series Classification | [PDF](papers/482.pdf) |
| 483 | **[Opt-Miner 的网页检索消融中，七项有六项提高](reports/483.md#zh)**<br>Opt-Miner: Empowering Information-Seeking Agent with Tree-Guided Data Synthesis for Optimization Modeling | [PDF](papers/483.pdf) |
| 488 | **[CIFAR100C 的 Tent 准确率在两张表里相差 0.09 个百分点](reports/488.md#zh)**<br>Zeroth-Order Forward-Only SNN Training Inspiring Neuromorphic On-Chip Learning | [PDF](papers/488.pdf) |
| 490 | **[ALER 式（55）将任意子空间的最优投影等同于选取坐标](reports/490.md#zh)**<br>Adversarial Latent Embedding Repair for LLM Continual Learning | [PDF](papers/490.pdf) |
| 1063 | **[式（11）去掉了条件概率，等式两端不再相等](reports/1063.md#zh)**<br>Abductive Reasoning with Probabilistic Commonsense | [PDF](papers/1063.pdf) |
| 1065 | **[递归模型图 10 对准确率高低的描述与曲线相反](reports/1065.md#zh)**<br>One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models | [PDF](papers/1065.pdf) |
| u53 | **[表 3 的偏好票数超出了每人每段投一票的上限](reports/u53.md#zh)**<br>LiteVSR: Lightweight Adaptation of Frozen Diffusion Transformers for Video Super-Resolution | [PDF](papers/u53.pdf) |
| liu26eh | **[CondiQuant 式（1）连续两次乘量化比例，无法还原区间端点](reports/liu26eh.md#zh)**<br>Condition Number Based Low-Bit Quantization for Image Super-Resolution | [PDF](papers/liu26eh.pdf) |
| lu26aj | **[引理 B.3 将带偏置网络的插值结论用于无偏置网络](reports/lu26aj.md#zh)**<br>Contextual Rollout Bandits for Reinforcement Learning with Verifiable Rewards | [PDF](papers/lu26aj.pdf) |
| lv26k | **[表 5 中五项基线 mAP 与同一行 20 类 AP 的均值不符](reports/lv26k.md#zh)**<br>Knowing the Unknown: Interpretable Open-World Object Detection via Concept Decomposition Model | [PDF](papers/lv26k.pdf) |
| qiu26j | **[命题 F.1 略去各答案的路径条数，线性化后赢家可逆转](reports/qiu26j.md#zh)**<br>HyPER: Bridging Exploration and Exploitation for Scalable LLM Reasoning with Hypothesis Path Expansion and Reduction | [PDF](papers/qiu26j.pdf) |
| wang26jn | **[附录列出的八张 H200 与 1600 GB 总显存不符](reports/wang26jn.md#zh)**<br>DR-MMSearchAgent: Deepening Reasoning in Multimodal Search Agents | [PDF](papers/wang26jn.pdf) |
| wu26g | **[表 2 与同页正文的两项参数降幅均相差 0.15 个百分点](reports/wu26g.md#zh)**<br>LSGQuant: Layer-Sensitivity Guided Quantization for One-Step Diffusion Real-World Video Super-Resolution | [PDF](papers/wu26g.pdf) |
| zhang26hm | **[VaSMP 的整数分配可能越过参数加权的位宽预算](reports/zhang26hm.md#zh)**<br>Q-DiT4SR: Exploration of Detail-Preserving Diffusion Transformer Quantization for Real-World Image Super-Resolution | [PDF](papers/zhang26hm.pdf) |

<a id="tier3"></a>

## 三级 · 引文、图表标注或排印问题

| 编号 | 论文与问题报告 | 原件 |
|---:|---|---|
| 330 | **[SAKE 对图 4 的高斯分量数给出两种标注](reports/330.md#zh)**<br>Exploring More to Solve More: Boosting Diversity in Text Diffusion Models via Entropy-Based Guidance | [PDF](papers/330.pdf) |
| 368 | **[Caracal 表 3 将所引 340M 协议标成了 345M](reports/368.md#zh)**<br>Caracal: Causal Architecture via Spectral Mixing | [PDF](papers/368.pdf) |
| 369 | **[StableDRL 首页 Sudoku 对照标注比表 1 高 0.1 个百分点](reports/369.md#zh)**<br>Stabilizing Reinforcement Learning for Diffusion Language Models | [PDF](papers/369.pdf) |
| 380 | **[MHaluBench 原论文的会议在参考文献中写成了 ICLR](reports/380.md#zh)**<br>MM-Snowball: Evaluating and Mitigating Hallucination Snowballing in Multimodal Multi-Turn Dialogue | [PDF](papers/380.pdf) |
| 1181 | **[TaRO 的两个失败案例在图 7，正文指向图 6(b)](reports/1181.md#zh)**<br>Temporal-Aware Reasoning Optimization for Video Temporal Grounding | [PDF](papers/1181.pdf) |
| u12 | **[角度区间漏掉右端点，AI2D 的相邻分组有重叠](reports/u12.md#zh)**<br>Circle-RoPE: Cone-like Decoupled Rotary Positional Embedding for Vision-Language Models | [PDF](papers/u12.pdf) |
| u65 | **[表 1 图注对同一宽度同时写 8 和 4](reports/u65.md#zh)**<br>Speculative Safety Honeypot: Toward Proactive Defense Against Multi-turn Agent Attacks | [PDF](papers/u65.pdf) |
| u109 | **[图 5 图注把策略熵和回答长度的位置写反](reports/u109.md#zh)**<br>GXPO: Group Cross-Lingual Relative Policy Optimization for Code Generation | [PDF](papers/u109.pdf) |
| u111 | **[RULER 的同一预算降幅写成 18.3% 和 18.7%](reports/u111.md#zh)**<br>TileSparse: Arithmetic-Intensity-Aware Sparse Attention for Compute-Bound LLM Decoding | [PDF](papers/u111.pdf) |
| xing26b | **[首页单位 1 将 University 的 i 和 v 对调](reports/xing26b.md#zh)**<br>Temporal-Emerged Prompting for Segment Anything in Multiframe Infrared Small Target Detection | [PDF](papers/xing26b.pdf) |

<a id="discussion"></a>

## 学术讨论 · 对公开猜想的回应

| 编号 | 论文与讨论 | 原件 |
|---:|---|---|
| 370 | **[FSQ 两项全局最优假说的反例](reports/370.md#zh)**<br>Optimality of FSQ Tokens for Continuous Diffusion for Categorical Data with Application to Text-to-Speech | [PDF](papers/370.pdf) |
| 371 | **[标准高斯样本下，猜想 4.1 的两个最优值仍可持续分离](reports/371.md#zh)**<br>Characterization of Gaussian Universality Breakdown in High-Dimensional Empirical Risk Minimization | [PDF](papers/371.pdf) |

<a id="criteria"></a>

## 纳入与分级

初始清单含 118 条去重记录，补查[会务题录](https://icml.cc/static/virtual/data/icml-2026-orals-posters.json)和[正式论文集](https://proceedings.mlr.press/v306/)。以定稿首页作者与机构的对应关系为准。仅在会务登记、致谢或实习说明中出现华为，不能据此纳入。441、480 首页只写 Noah’s Ark Lab，报告中另附实验室归属依据。

有确认问题的论文每篇只计一次，按证据支持的最高等级列出。一级影响主要理论命题的适用范围。二级涉及局部结果、界限、比较或复现设置。三级仅涉及确定的引文、标签或排印问题。等级只针对所列段落。证据不足的线索不列为问题，也不能由这份清单估计整场会议的错误率。

另见[复算方法](VERIFY.md)、[复算代码](checks.py)、[外部来源哈希](upstream.csv)及[包内文件哈希](SHA256SUMS.txt)。
