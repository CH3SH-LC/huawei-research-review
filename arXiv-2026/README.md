# 2026 年首发 · 华为署名预印本核查

[English](index.en.md)　·　[首页](../README.md)　·　[数据](confirmed.csv)　·　[原文和来源](sources.csv)　·　[离线核验](VERIFY.md)

本组按 arXiv 首发年份归档。核查只涉及所列版本，修订时间可能晚于首发年份。报告不判断会议归属、录用或发表状态。

本组未计入会议和期刊统计。

每篇按影响最大的确证问题计一次。核查未判断作者动机，也不能据此认定学术不端。

| 版本说明 | I | II | III | 合计 |
|---|---:|---:|---:|---:|
| 其他署名预印本 | 2 | 120 | 33 | 155 |
| 全部 | 2 | 120 | 33 | 155 |

I · 主要结论须修正或补充条件

II · 局部实质问题

III · 标注、引文或排印问题

## 其他署名预印本

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| I | [Analytical Provisioning for Attention-FFN Disaggregated LLM Serving under Stochastic Workloads](reports/R260121351.md)<br>2601.21351v4 | r = 24 时，论文的高斯修正无法解释图 3 的吞吐差距 | [PDF](papers/R260121351.pdf) · [核验](checks/R260121351.py) |
| I | [DCRL: Decoupling and Coupling Reinforcement Learning via Policy-Reward Manifold Alignment](reports/R260927572.md)<br>2609.27572v1 | 定理 3.3 从提示变化推到策略与奖励分布之差，缺少一个等式 | [PDF](papers/R260927572.pdf) · [核验](checks/R260927572.py) |
| II | [SWE-Lego: Pushing the Limits of Supervised Fine-tuning for Software Issue Resolving](reports/R260101426.md)<br>2601.01426v2 | 图 11a 的两条曲线在 K = 1 和 2 重合，未显示所有 K 下都领先 | [PDF](papers/R260101426.pdf) · [核验](checks/R260101426.py) |
| II | [Punctuation-aware Hybrid Trainable Sparse Attention for Large Language Models](reports/R260102819.md)<br>2601.02819v1 | 表 2 的 48.28 只对应稠密推理，表 3 的 Top-K=4 排名按分项等权计算会翻转 | [PDF](papers/R260102819.pdf) · [核验](checks/R260102819.py) |
| II | [HAPS: Hierarchical LLM Routing with Joint Architecture and Parameter Search](reports/R260105903.md)<br>2601.05903v2 | 按 500 道二元题和三个种子，HAPS 的 47.40 ± 0.90 不能同时成立 | [PDF](papers/R260105903.pdf) · [核验](checks/R260105903.py) |
| II | [How Does Personalized Memory Shape LLM Behavior? Benchmarking Rational Preference Utilization in Personalized Assistants](reports/R260116621.md)<br>2601.16621v1 | 表 11 的 GPT-4.1 加 RP-Reasoner 总体微准确率低于两个分组 | [PDF](papers/R260116621.pdf) · [核验](checks/R260116621.py) |
| II | [Sparsity-Aware Low-Rank Representation for Efficient Fine-Tuning of Large Language Models](reports/R260116991.md)<br>2601.16991v3 | 表 2 中 SALR 在一项 MMLU 比较落后，另一项打平 | [PDF](papers/R260116991.pdf) · [核验](checks/R260116991.py) |
| II | [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](reports/R260118595.md)<br>2601.18595v1 | 每道题的思维链生成次数可以超出文中给出的上限 | [PDF](papers/R260118595.pdf) · [核验](checks/R260118595.py) |
| II | [Beyond Speedup -- Utilizing KV Cache for Sampling and Reasoning](reports/R260120326.md)<br>2601.20326v1 | 快慢思考切换器的输入有两种不等价的汇总方式 | [PDF](papers/R260120326.pdf) · [核验](checks/R260120326.py) |
| II | [ARTIS: Agentic Risk-Aware Test-Time Scaling via Iterative Simulation](reports/R260201709.md)<br>2602.01709v3 | ARTIS 的两项明细未覆盖表 5 总数，新增生成量中自评占比不足一半 | [PDF](papers/R260201709.pdf) · [核验](checks/R260201709.py) |
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](reports/R260210999.md)<br>2602.10999v1 | 表 9 的 29 个仓库合计 1,616 个任务，比表题少 39 个 | [PDF](papers/R260210999.pdf) · [核验](checks/R260210999.py) |
| II | [Automated Optimization Modeling via a Localizable Error-Driven Perspective](reports/R260211164.md)<br>2602.11164v1 | 表 1 中两项基线的宏平均与六项成绩不符 | [PDF](papers/R260211164.pdf) · [核验](checks/R260211164.py) |
| II | [BrowseComp-$V^3$: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents](reports/R260212876.md)<br>2602.12876v2 | 表 2 的四个平均成功率无法按图 2 的题数复算 | [PDF](papers/R260212876.pdf) · [核验](checks/R260212876.py) |
| II | [VETime: Vision Enhanced Zero-Shot Time Series Anomaly Detection](reports/R260216681.md)<br>2602.16681v4 | 按表 1 声明排除星号结果后，VETime 在 44 项中应有 25 次第一 | [PDF](papers/R260216681.pdf) · [核验](checks/R260216681.py) |
| II | [FastCode: Fast and Cost-Efficient Code Understanding and Reasoning](reports/R260301012.md)<br>2603.01012v2 | LongCodeQA 的美元费用随长度翻倍，正文称按平方增长 | [PDF](papers/R260301012.pdf) · [核验](checks/R260301012.py) |
| II | [Cross-Resolution Distribution Matching for Diffusion Distillation](reports/R260306136.md)<br>2603.06136v2 | 表 1 中 YOSO 的 HPS 均值与四个分项不符 | [PDF](papers/R260306136.pdf) · [核验](checks/R260306136.py) |
| II | [UIS-Digger: Towards Comprehensive Research Agent Systems for Real-world Unindexed Information Seeking](reports/R260308117.md)<br>2603.08117v3 | 图 4 记录了训练前的 crawl 调用，正文却称从未调用 | [PDF](papers/R260308117.pdf) · [核验](checks/R260308117.py) |
| II | [Scene Generation at Absolute Scale: Utilizing Semantic and Geometric Guidance From Text for Accurate and Interpretable 3D Indoor Scene Generation](reports/R260313910.md)<br>2603.13910v2 | 算法 1 返回时尚未评估表 4 的最后一轮相机尺度 | [PDF](papers/R260313910.pdf) · [核验](checks/R260313910.py) |
| II | [Towards Generalizable Robotic Manipulation in Dynamic Environments](reports/R260315620.md)<br>2603.15620v3 | 相同的 35 个任务分数给出了两个不同的 π0.5 均值 | [PDF](papers/R260315620.pdf) · [核验](checks/R260315620.py) |
| II | [Discovering Decoupled Function Modules in Large Language Models](reports/R260317823.md)<br>2603.17823v1 | 式 (7) 的分子减去标准差，不能一般地得到零均值 | [PDF](papers/R260317823.pdf) · [核验](checks/R260317823.py) |
| II | [MagicSeg: Open-World Segmentation Pretraining via Counterfactural Diffusion-Based Auto-Generation](reports/R260319575.md)<br>2603.19575v1 | 提高前景预测概率时，式（4）的 Dice 项增大，公开实现却减小 | [PDF](papers/R260319575.pdf) · [核验](checks/R260319575.py) |
| II | [RLVR Training of LLMs Does Not Improve Thinking Ability for General QA: Evaluation Method and a Simple Solution](reports/R260320799.md)<br>2603.20799v1 | 19.29% 的增益对应更换回答阶段，正文却标为更换思考阶段 | [PDF](papers/R260320799.pdf) · [核验](checks/R260320799.py) |
| II | [CoRA: Boosting Time Series Foundation Models for Multivariate Forecasting through Correlation-aware Adapter](reports/R260321828.md)<br>2603.21828v1 | 按表头核对，Moment 与 Timer 的 40 个 MSE 均值全部交叉对应 | [PDF](papers/R260321828.pdf) · [核验](checks/R260321828.py) |
| II | [Fast and Accurate Probing of In-Training LLMs' Downstream Performances](reports/R260401025.md)<br>2604.01025v2 | 三种模型的评估成本交点都早于准备时间和单次成本所支持的结果 | [PDF](papers/R260401025.pdf) · [核验](checks/R260401025.py) |
| II | [OP-GRPO: Efficient Off-Policy GRPO for Flow-Matching Models](reports/R260404142.md)<br>2604.04142v1 | 表 2 的 0.567 无法由同一行六项等权平均得到 | [PDF](papers/R260404142.pdf) · [核验](checks/R260404142.py) |
| II | [HAWK: Head Importance-Aware Visual Token Pruning in Multimodal Models](reports/R260407812.md)<br>2604.07812v1 | HAWK 把剪枝率代入保留比例公式，所得词元数与表 2 不符 | [PDF](papers/R260407812.pdf) · [核验](checks/R260407812.py) |
| II | [HiFloat4 Format for Language Model Pre-training on Ascend NPUs](reports/R260408826.md)<br>2604.08826v2 | 按图 4a 的损失指标，未加稳定化的 HiF4 落后于双项稳定化的 NVFP4 | [PDF](papers/R260408826.pdf) · [核验](checks/R260408826.py) |
| II | [StreamCacheVGGT: Streaming Visual Geometry Transformers with Robust Scoring and Hybrid Cache Compression](reports/R260415237.md)<br>2604.15237v2 | ETH3D 的 200K 结果优于 OVGGT 同预算行，但未超过表中全部基线 | [PDF](papers/R260415237.pdf) · [核验](checks/R260415237.py) |
| II | [Face Anything: 4D Face Reconstruction from Any Image Sequence](reports/R260419702.md)<br>2604.19702v2 | 表 8 按三项指标计算名次，最终模型无法复现表列的并列第一 | [PDF](papers/R260419702.pdf) · [核验](checks/R260419702.py) |
| II | [Compile-Time Java Stream Fusion via mapMulti](reports/R260502691.md)<br>2605.02691v1 | 表 2 中 Hone 的加速比超过正文所说的最高 5 倍 | [PDF](papers/R260502691.pdf) · [核验](checks/R260502691.py) |
| II | [Direct Product Flow Matching: Decoupling Radial and Angular Dynamics for Few-Shot Adaptation](reports/R260505054.md)<br>2605.05054v1 | 命题 1 从一条测地线上的零误差推不出翘曲函数全局恒定 | [PDF](papers/R260505054.pdf) · [核验](checks/R260505054.py) |
| II | [Accelerating MoE with Dynamic In-Switch Computing on Multi-GPUs](reports/R260505607.md)<br>2605.05607v1 | 第 VII-B 节两项参数与所列公开模型配置相差一倍 | [PDF](papers/R260505607.pdf) · [核验](checks/R260505607.py) |
| II | [Tackling the Data-Parallel Load Balancing Bottleneck in LLM Serving: Practical Online Routing at Scale](reports/R260506113.md)<br>2605.06113v3 | 部署版 BR-H 的 P95 时延只在排除预知结果的参考行后才最低 | [PDF](papers/R260506113.pdf) · [核验](checks/R260506113.py) |
| II | [FocuSFT: Bilevel Optimization for Dilution-Aware Long-Context Fine-Tuning](reports/R260509932.md)<br>2605.09932v1 | GPQA 的两项 pass@1 不能由 198 题各投出一个答案得到 | [PDF](papers/R260509932.pdf) · [核验](checks/R260509932.py) |
| II | [Enhancing Instruction Prefetching via Cache and TLB Management](reports/R260512433.md)<br>2605.12433v1 | 图 19 的两项命中率在正文中归给了另一种预取器 | [PDF](papers/R260512433.pdf) · [核验](checks/R260512433.py) |
| II | [TurboVGGT: Fast Visual Geometry Reconstruction with Adaptive Alternating Attention](reports/R260514315.md)<br>2605.14315v2 | 同为 7-Scenes、步长 3，微调 VGGT 的推理耗时有两种记录 | [PDF](papers/R260514315.pdf) · [核验](checks/R260514315.py) |
| II | [PSD: Pushing the Pareto Frontier of Diffusion LLMs via Parallel Speculative Decoding](reports/R260515609.md)<br>2605.15609v1 | 图 3 中 LoPA 的 GSM8K 降幅约为 0.99 个百分点，正文写成 2.0 | [PDF](papers/R260515609.pdf) · [核验](checks/R260515609.py) |
| II | [XSearch: Explainable Code Search via Concept-to-Code Alignment](reports/R260516046.md)<br>2605.16046v2 | 表 5 缺少正文所述的只去掉类型嵌入的对照 | [PDF](papers/R260516046.pdf) · [核验](checks/R260516046.py) |
| II | [CAM-Bench: A Benchmark for Computational and Applied Mathematics in Lean](reports/R260517255.md)<br>2605.17255v1 | Kimi-k2.6 的 2.25% 与按 778 个文件逐个计分的规则不相容 | [PDF](papers/R260517255.pdf) · [核验](checks/R260517255.py) |
| II | [Fast and Stable Triangular Inversion for Delta-Rule Linear Transformers](reports/R260521325.md)<br>2605.21325v2 | 算法 6 的残差使用相反的符号，能把已经正确的逆矩阵改错 | [PDF](papers/R260521325.pdf) · [核验](checks/R260521325.py) |
| II | [Claw-Anything: Benchmarking Always-On Personal Assistants with Broader Access to User's Digital World](reports/R260526086.md)<br>2605.26086v1 | Claude Sonnet 4.5 的分组通过率无法合成表 2 的 28.0% | [PDF](papers/R260526086.pdf) · [核验](checks/R260526086.py) |
| II | [Greening AI Inference with Accuracy and Latency-aware User Incentives](reports/R260527309.md)<br>2605.27309v1 | 时延效用公式在图示范围内无定义，且取不到正文的 0.8 | [PDF](papers/R260527309.pdf) · [核验](checks/R260527309.py) |
| II | [EdgeFlow: Edge-Map Augmented VLM-Based Flowchart Processing for Industrial Requirements Engineering](reports/R260527332.md)<br>2605.27332v1 | FlowVQA 公开结果少 15 条，节点总数与表 I 也不同 | [PDF](papers/R260527332.pdf) · [核验](checks/R260527332.py) |
| II | [HPO: Hysteretic Policy Optimization for Stable and Efficient Training under Sparse-Reward Regime](reports/R260530201.md)<br>2605.30201v1 | 一组中间对照无法分别隔离三项改动 | [PDF](papers/R260530201.pdf) · [核验](checks/R260530201.py) |
| II | [TunerDiT: Training-free Progressive Steering of Diffusion Transformer for Consistent Multi-Event Video Generation](reports/R260531590.md)<br>2605.31590v1 | 表 1b 的人评人数分别写成 18 和 14，另有一处指标名混用 | [PDF](papers/R260531590.pdf) · [核验](checks/R260531590.py) |
| II | [What Makes Interaction Trajectories Effective for Training Terminal Agents?](reports/R260603461.md)<br>2606.03461v1 | 表 24 所列四类合计比标称总数少 558 条，另有两处效果量不一致 | [PDF](papers/R260603461.pdf) · [核验](checks/R260603461.py) |
| II | [IEA: Amateur-Friendly Conversational Image Editing Agent via Three Stages of Multitask Alignment](reports/R260608016.md)<br>2606.08016v1 | 表 2 的四个负值超出工具有效性奖励的范围 | [PDF](papers/R260608016.pdf) · [核验](checks/R260608016.py) |
| II | [AlloSpatial: Agentic Harness Framework for Spatial Reasoning in Foundation Models](reports/R260608952.md)<br>2606.08952v1 | MindCube 表中 Think3D 的总分高于全部分项，与计入 BLINK 的跨基准均分一致 | [PDF](papers/R260608952.pdf) · [核验](checks/R260608952.py) |
| II | [FlashTTS: Fast Streaming TTS with MTP Acceleration and X-pred Mean Flow Distillation](reports/R260609141.md)<br>2606.09141v2 | 正文称逐项报告 95% 置信区间，表 1 仅列 CMOS 点估计 | [PDF](papers/R260609141.pdf) · [核验](checks/R260609141.py) |
| II | [IMUG-Bench: Benchmarking Unified Multimodal Models on Interleaved Understanding and Generation](reports/R260609169.md)<br>2606.09169v1 | 表 5 有五项任务只列单一输出模态，与“每个样本”图文交错的描述不符 | [PDF](papers/R260609169.pdf) · [核验](checks/R260609169.py) |
| II | [Internalizing Geometric Law: Learning from Solver Residuals for Precision-Critical Generation](reports/R260609278.md)<br>2606.09278v1 | 内心示例给满足全部几何条件的初始点加了 50,000 的惩罚 | [PDF](papers/R260609278.pdf) · [核验](checks/R260609278.py) |
| II | [OmniOPSD: Rationale-Privileged On-Policy Self-Distillation for Affective Computing](reports/R260615920.md)<br>2606.15920v3 | 表 1 的 OPPO 九项均分与列出的分数不符 | [PDF](papers/R260615920.pdf) · [核验](checks/R260615920.py) |
| II | [Reasoning as Intersection: Consensus-Frame Alignment for Visual Focus in Video-MLLMs](reports/R260618441.md)<br>2606.18441v1 | 图 3 的帧集合和权重算不出右侧的先验概率 | [PDF](papers/R260618441.pdf) · [核验](checks/R260618441.py) |
| II | [Score Approximation for Diffusion Models on Arbitrary Low-Dimensional Structures](reports/R260619894.md)<br>2606.19894v2 | 附录的采样规则得不到两组各 16,384 个原子 | [PDF](papers/R260619894.pdf) · [核验](checks/R260619894.py) |
| II | [R$^2$-Searcher: Calibrating Retrieval and Reasoning Boundaries for Agentic Search](reports/R260628566.md)<br>2606.28566v1 | 表 1 的两行平均 F1 不相容，图 4(d) 的相对增幅也与正文不同 | [PDF](papers/R260628566.pdf) · [核验](checks/R260628566.py) |
| II | [MEPA: Multi-Scale Representation Alignment for Visual Autoregressive Modeling with Mixture of Experts](reports/R260700371.md)<br>2607.00371v1 | 式（4）把概率相加，式（6）与（10）会漏掉选中的专家 | [PDF](papers/R260700371.pdf) · [核验](checks/R260700371.py) |
| II | [UBEP: Re-architecting Expert Parallelism Communication Library for Production Superpods](reports/R260706202.md)<br>2607.06202v2 | 算法 1 在只剩一个候选专家时仍可反复进入同一状态 | [PDF](papers/R260706202.pdf) · [核验](checks/R260706202.py) |
| II | [SpeedyGS: Content-Aware 3D Gaussian Splatting Compression via Two-Stage Optimization](reports/R260712656.md)<br>2607.12656v1 | Ours-Fast 的高码率大小分别写成 7.03 和 7.23 MB | [PDF](papers/R260712656.pdf) · [核验](checks/R260712656.py) |
| II | [OmniaBench: Benchmarking General AI Agents Across Diverse Scenarios](reports/R260714989.md)<br>2607.14989v1 | 两张数据集统计表中的工具数和实体数无法按任务数复得 | [PDF](papers/R260714989.pdf) · [核验](checks/R260714989.py) |
| II | [RAMP: Robust Ad Recommendation Under Limited Personalized-Feature Availability via Masking and Alignment Pathways](reports/R260717473.md)<br>2607.17473v1 | 图 3a 选用的两种主干都不是表 4 中表现最好的 PP 配置 | [PDF](papers/R260717473.pdf) · [核验](checks/R260717473.py) |
| II | [RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](reports/R260718060.md)<br>2607.18060v3 | 表 1 中两条基线的总分不符合表注的统一加权规则 | [PDF](papers/R260718060.pdf) · [核验](checks/R260718060.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](reports/R260719223.md)<br>2607.19223v3 | 按数据集逐项看，表 1 和表 8 各有一项未取得正文所述的加速优势 | [PDF](papers/R260719223.pdf) · [核验](checks/R260719223.py) |
| II | [Adaptive Depth Sparse Framework: Similarity-Driven Resource Allocation for Pre-Trained LLMs](reports/R260721291.md)<br>2607.21291v1 | 保留率为 90% 时，表 2 的最低困惑度属于 DLO | [PDF](papers/R260721291.pdf) · [核验](checks/R260721291.py) |
| II | [ACRL: Adaptive Control of Training-Inference Discrepancy for Stable Reinforcement Learning](reports/R260724062.md)<br>2607.24062v1 | 绝对概率差较大的词元，权重校正幅度反而可能更小 | [PDF](papers/R260724062.pdf) · [核验](checks/R260724062.py) |
| II | [HiFloat4 Format for End-To-End Reinforcement Learning Post-Training of Large Language Models](reports/R260726515.md)<br>2607.26515v2 | 表 4 的两项 AIME24 差距都比表内基线相减多 0.61 个百分点 | [PDF](papers/R260726515.pdf) · [核验](checks/R260726515.py) |
| II | [CinemaTraj: Composing Atomic Camera Trajectories for 3D Scenes with LLM Agents](reports/R260726910.md)<br>2607.26910v1 | 附录 J 引用表 B.2 时把每场景 10 秒写成 25 秒 | [PDF](papers/R260726910.pdf) · [核验](checks/R260726910.py) |
| II | [FAST-GS: Frequency Aware Space-time Gaussian Splatting for Photorealistic Dynamic Novel View Synthesis](reports/R260801958.md)<br>2608.01958v2 | Coffee Martini 的 PSNR 在指定比较组内排第一，正文写成第二 | [PDF](papers/R260801958.pdf) · [核验](checks/R260801958.py) |
| II | [Beyond Average Performance: Dynamic Instance Clustering and Specialized Algorithm Design in LLM-Assisted Evolutionary Search](reports/R260803129.md)<br>2608.03129v1 | 表 8 的 CVRP 最佳样本组中 DyCA 排第三 | [PDF](papers/R260803129.pdf) · [核验](checks/R260803129.py) |
| II | [SlimVLM: Sensitivity-aware Dynamic Structured Pruning with Adaptive Visual Token Selection for Efficient Vision-Language Models](reports/R260803580.md)<br>2608.03580v1 | 表 1 的 Wanda-sp 九项相对成绩均值为 46.66%，表列 55.23% | [PDF](papers/R260803580.pdf) · [核验](checks/R260803580.py) |
| II | [RoRA: Role-Oriented Regional Allocation for Visual Token Pruning in MLLMs](reports/R260807088.md)<br>2608.07088v1 | RoRA 在 LLaVA-Next 保留 320 个 token 时的均值约为 93.45%，表中为 95.5% | [PDF](papers/R260807088.pdf) · [核验](checks/R260807088.py) |
| II | [Multi-Branch Policy Optimization for Multimodal Large Language Models](reports/R260807581.md)<br>2608.07581v1 | 表 2、表 3 各有一项未领先，另有一处增幅与分数不符 | [PDF](papers/R260807581.pdf) · [核验](checks/R260807581.py) |
| II | [Vision Meets WiFi: Physics-Grounded Estimation of Volumetric Mechanical Properties](reports/R260807726.md)<br>2608.07726v2 | 增加发射器后六项误差中只有两项下降 | [PDF](papers/R260807726.pdf) · [核验](checks/R260807726.py) |
| II | [UserToolBench: A User-Profile-Hidden Benchmark for Personalized Decision Making in Tool-Use LLMs](reports/R260810042.md)<br>2608.10042v1 | 表 12 的七个模型中，五个最常见的是顺序或依赖错误，两个最常见的是工具选错 | [PDF](papers/R260810042.pdf) · [核验](checks/R260810042.py) |
| II | [KV-Pipe: On the Relation Between KV Sharing and Pipeline Parallel Efficiency in LLMs](reports/R260815943.md)<br>2608.15943v2 | 三组迭代耗时降幅使用了不一致的分母 | [PDF](papers/R260815943.pdf) · [核验](checks/R260815943.py) |
| II | [OptiMAS: Automatically Optimize Multi-Agent System](reports/R260821918.md)<br>2608.21918v1 | WorkBench 上 Gemini3 的增益被少写了 5.7 个百分点 | [PDF](papers/R260821918.pdf) · [核验](checks/R260821918.py) |
| II | [SHIFT-LLM: Distribution Shift Correction in Depth-Pruned LLMs](reports/R260825068.md)<br>2608.25068v1 | 七项任务均值与表 4、表 12 不符，影响正文报告的微调增益 | [PDF](papers/R260825068.pdf) · [核验](checks/R260825068.py) |
| II | [RideSkill: A Hierarchical Algorithm for Generalized Ride Sharing with LLM-Driven Automatic Evolution](reports/R260902250.md)<br>2609.02250v2 | 长途目标下的乘车时间增量扣除绕行后还剩 0.29 分钟 | [PDF](papers/R260902250.pdf) · [核验](checks/R260902250.py) |
| II | [EnvCraft: Synthesizing Executable Environments in Agentic RL for Claw-like Agent](reports/R260905576.md)<br>2609.05576v1 | 正文称每个基准独立评估 3 次，附录写每个模型 8 次 | [PDF](papers/R260905576.pdf) · [核验](checks/R260905576.py) |
| II | [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](reports/R260907258.md)<br>2609.07258v1 | 第二阶段的预热比例在正文和附录相差一倍 | [PDF](papers/R260907258.pdf) · [核验](checks/R260907258.py) |
| II | [AlgoEvo: Self-Evolving Agentic Search for Automated Algorithm Discovery](reports/R260915820.md)<br>2609.15820v2 | 表 4 的超体积值超出附录规定的归一化范围 | [PDF](papers/R260915820.pdf) · [核验](checks/R260915820.py) |
| II | [Correlation-Aware Structured Pruning for Large Language Models](reports/R260922131.md)<br>2609.22131v1 | 20% 剪枝时，FLAP 的七项准确率均值被低报 | [PDF](papers/R260922131.pdf) · [核验](checks/R260922131.py) |
| II | [PhyMo: A Physical-Field Modality for Multimodal AI4Physics](reports/R260927554.md)<br>2609.27554v1 | Boreas 的均值排名与摘要概括有出入，表 3 的增幅也超出三个分项的上限 | [PDF](papers/R260927554.pdf) · [核验](checks/R260927554.py) |
| II | [PQ-HSA: Reusing Product-Quantized Scores for Hybrid Sparse-Approximate Attention](reports/R260933746.md)<br>2609.33746v1 | 附录 C 缺少正文指定的成本模型拟合系数 | [PDF](papers/R260933746.pdf) · [核验](checks/R260933746.py) |
| II | [QiYao-M: Multimodal Time Series Foundation Model with Role-Aware Modeling of Endogenous and Exogenous Modalities](reports/R260934842.md)<br>2609.34842v1 | Climate 表中 CALF 的四项 MAE 与平均值不符 | [PDF](papers/R260934842.pdf) · [核验](checks/R260934842.py) |
| II | [EviSplat: Preserving Multi-View Evidence in 3D Gaussian Splatting for Open-Vocabulary Segmentation](reports/R260934853.md)<br>2609.34853v1 | 图 C.3 的两项存储量不符合文中的计量公式，图 3 也少于正文所说的三个查询 | [PDF](papers/R260934853.pdf) · [核验](checks/R260934853.py) |
| II | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](reports/R260934971.md)<br>2609.34971v2 | 正文称单工具表示变体与原始得分相差不超过 0.10，表 8 中有两处相差 0.23 | [PDF](papers/R260934971.pdf) · [核验](checks/R260934971.py) |
| II | [Sage: Formalization with Semantic Correction](reports/R260935790.md)<br>2609.35790v3 | 223 道 IMO 题中有多少道断言题？两处统计相差 3 道 | [PDF](papers/R260935790.pdf) · [核验](checks/R260935790.py) |
| II | [AVSG: Accelerated Vectorized Sparse Gather for Efficient KV Cache Offload in Sparse-Attention LLM Serving](reports/R260937538.md)<br>2609.37538v2 | 表 2 的每芯片显存使用差约为 2.50 GB，正文写约 4 GB | [PDF](papers/R260937538.pdf) · [核验](checks/R260937538.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](reports/R260937889.md)<br>2609.37889v1 | 表 8 默认行的六项成绩不能得到所列均值 70.67 | [PDF](papers/R260937889.pdf) · [核验](checks/R260937889.py) |
| II | [Does This Action Still Explain the Task? Reverse Scoring for Diffusion Language Model Agents](reports/R260938536.md)<br>2609.38536v1 | 反向策略与原条件分布何时一致，文中的两项判断都有反例 | [PDF](papers/R260938536.pdf) · [核验](checks/R260938536.py) |
| II | [Disentangling Self-Distillation: Measuring and Modeling Acquisition and Retention](reports/R260939494.md)<br>2609.39494v2 | 表 3a 的五档更新率没有涵盖图 2a 结论所用的最高档 | [PDF](papers/R260939494.pdf) · [核验](checks/R260939494.py) |
| II | [The Weakest Link: Distilling LLM Reasoning with Worst-Case Constrained Reinforcement Learning](reports/R261000332.md)<br>2610.00332v1 | 式 (5) 的惩罚晚一步，附录 D 的负阈值也无法筛出图 2 所需的轨迹 | [PDF](papers/R261000332.pdf) · [核验](checks/R261000332.py) |
| II | [Neither Black nor White: Balancing Semantic and Collaborative Signals with Graph-Informed Semantic IDs (GrIS)](reports/R261001533.md)<br>2610.01533v1 | 表 5 的 Sports 和 Toys 两组指标顺序与表 3、表 7 相反 | [PDF](papers/R261001533.pdf) · [核验](checks/R261001533.py) |
| II | [Outcome-Guided On-Policy Self-Distillation](reports/R261005070.md)<br>2610.05070v1 | 按文中每题 12 次、每套 30 题的口径，两个 OG-OPSD 分数无法由单轮计数得到 | [PDF](papers/R261005070.pdf) · [核验](checks/R261005070.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](reports/R261006011.md)<br>2610.06011v1 | 表 5 的接受长度在六项和五项上提高，正文分别少数一项 | [PDF](papers/R261006011.pdf) · [核验](checks/R261006011.py) |
| II | [Rethinking Faithfulness in LLMs: A Pairwise Context-Sensitive Perspective](reports/R261007894.md)<br>2610.07894v1 | 表 1 中过度回答率较高的模型有 34 个，正文写成 35 个 | [PDF](papers/R261007894.pdf) · [核验](checks/R261007894.py) |
| II | [Climbing the Design Ladder: Sequential Knowledge Distillation for Early-Stage Circuit Timing Prediction](reports/R261008457.md)<br>2610.08457v1 | 一次异常就能改变 178 个绝对误差的中位数 | [PDF](papers/R261008457.pdf) · [核验](checks/R261008457.py) |
| II | [Memory Type Varies: Empowering LLM Agents for Long-Term Memory with Diverse Strategies](reports/R261011573.md)<br>2610.11573v1 | 表 7 中 MemoType 在 27 项比较中领先 25 项，MPNet 配合 LoCoMo 时两项低于 A-Mem | [PDF](papers/R261011573.pdf) · [核验](checks/R261011573.py) |
| II | [Kronecker Product Attention: Memory-Efficient KV Compression via Structured Factorization](reports/R261012657.md)<br>2610.12657v1 | 式 (10) 下头数拆分越不均衡，压缩倍数并不总是越高 | [PDF](papers/R261012657.pdf) · [核验](checks/R261012657.py) |
| II | [Diffusion Precipitation Generation with Medium-range Weather Forecasting](reports/R261012976.md)<br>2610.12976v1 | 图 9 中 GraphCast 的七个逐日差值平均约为 0.428，标注为 0.425 | [PDF](papers/R261012976.pdf) · [核验](checks/R261012976.py) |
| II | [AnyEdit: A Unified Framework for Speech and Singing Voice Editing with Real-World Environmental Consistency](reports/R261015665.md)<br>2610.15665v2 | 模拟噪声下两项语音错误率高于 Vevo2，真实中文歌声的 F0 相关性低于 SoulX-Singer | [PDF](papers/R261015665.pdf) · [核验](checks/R261015665.py) |
| II | [CrossPortrait: Cross-Species Portrait Animation via Adversarial Motion Alignment](reports/R261017532.md)<br>2610.17532v2 | 按文中计票规则，部分偏好结果已至少需要 571 次比较，超过所报 500 次 | [PDF](papers/R261017532.pdf) · [核验](checks/R261017532.py) |
| II | [ProAS: A Progress-Aware Advantage Shaping Framework for Multi-Turn Agentic Reinforcement Learning](reports/R261018683.md)<br>2610.18683v2 | WebShop 成功率的领先幅度由 13.1 缩至 3.6 个百分点 | [PDF](papers/R261018683.pdf) · [核验](checks/R261018683.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](reports/R261020538.md)<br>2610.20538v1 | 三项基线分数在主表与附录中不同，HTML 最低错误率也被同时归给两个模型 | [PDF](papers/R261020538.pdf) · [核验](checks/R261020538.py) |
| II | [FocusOPD: Structure-Guided On-Policy Distillation for Diffusion Models](reports/R261021250.md)<br>2610.21250v1 | 同样选 12 层，非连续方案在表 4 中五项更高、一项持平 | [PDF](papers/R261021250.pdf) · [核验](checks/R261021250.py) |
| II | [Compaction-Aware Reinforcement Learning For Ascend Triton Kernel Generation](reports/R261023950.md)<br>2610.23950v1 | 表 3 未列出表题所称的奖励消融，Level 2 的起点也与正文不同 | [PDF](papers/R261023950.pdf) · [核验](checks/R261023950.py) |
| II | [ReDT: Resolution-Decoupled Visual Geometry Transformer](reports/R261025517.md)<br>2610.25517v1 | 7-Scenes 的稀疏与密集采样冠军写反 | [PDF](papers/R261025517.pdf) · [核验](checks/R261025517.py) |
| II | [From Outcomes to Steps: Reliable Success-Aware Critic Learning for Long-Horizon Language Agents](reports/R261027623.md)<br>2610.27623v1 | 表 3 的两项 pass@4 平均为 62.71，正文和表格均报 62.47 | [PDF](papers/R261027623.pdf) · [核验](checks/R261027623.py) |
| II | [ECHO: Emergent Common-Mode Hidden Offsets Drive Vocabulary Collapse in Preference Optimization](reports/R261029410.md)<br>2610.29410v1 | 命题 2 漏掉了成对逻辑损失自身的二阶项 | [PDF](papers/R261029410.pdf) · [核验](checks/R261029410.py) |
| II | [Coupled Guidance for Flow Matching](reports/R261040109.md)<br>2610.40109v1 | 图像修补中，耦合 ΠGDM 并未在所有指标上胜过朴素 ΠGDM+ | [PDF](papers/R261040109.pdf) · [核验](checks/R261040109.py) |
| II | [Trainable Vector Quantization for Large Language Models](reports/R261041822.md)<br>2610.41822v1 | Llama2-70B 上的 QuIP# 配对比较有一处反例 | [PDF](papers/R261041822.pdf) · [核验](checks/R261041822.py) |
| II | [Specification-Aware Predictive Uncertainty Decomposition](reports/R261102956.md)<br>2611.02956v1 | 附录 M 没有正文所指的六种熵估计量对照结果 | [PDF](papers/R261102956.pdf) · [核验](checks/R261102956.py) |
| II | [O$^2$PD: Overlap-Gated On-Policy Distillation on Reliable Prefix](reports/R261107731.md)<br>2611.07731v1 | ESR 在第二组低于 OPD，算法 1 也漏掉了前缀损失的累加 | [PDF](papers/R261107731.pdf) · [核验](checks/R261107731.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](reports/R261107976.md)<br>2611.07976v2 | 表 1 五项基线成功率无法按公开题数和单次判分口径舍入得到 | [PDF](papers/R261107976.pdf) · [核验](checks/R261107976.py) |
| II | [Where Autonomy Belongs: A Separation of Powers for Agentic Program Evolution](reports/R261115309.md)<br>2611.15309v2 | 表 11 两组样本标准差低于三次运行所允许的下界 | [PDF](papers/R261115309.pdf) · [核验](checks/R261115309.py) |
| II | [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](reports/R261122113.md)<br>2611.22113v4 | 正文给出的刷新间隔增益范围漏掉两轮刷新时的结果 | [PDF](papers/R261122113.pdf) · [核验](checks/R261122113.py) |
| II | [From Rewarding What Models Say to How They Think: Attention Process Reward Model for LLM Reinforcement Learning](reports/R261130627.md)<br>2611.30627v1 | 表 7 对注意力建模增益的说明混用了两行结果 | [PDF](papers/R261130627.pdf) · [核验](checks/R261130627.py) |
| II | [Navigating the Boolean Hypercube: Sharpness-Aware Minimization Directly in Discrete Loss Landscapes](reports/R261136343.md)<br>2611.36343v1 | 四次试验的平均熵舍入后达到上限，表 5 所列标准差 5 比特无法成立 | [PDF](papers/R261136343.pdf) · [核验](checks/R261136343.py) |
| II | [Need-Aware Multi-Objective Reinforcement Learning for Emotionally Intelligent LLM Agents](reports/R261140462.md)<br>2611.40462v1 | 图 6 中与 Avg 相关性最高的是 NJud.，正文写成了 Ove. | [PDF](papers/R261140462.pdf) · [核验](checks/R261140462.py) |
| II | [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](reports/R261200862.md)<br>2612.00862v1 | 表 9 的高优先级记录占 30.8%，正文写作 32.4% | [PDF](papers/R261200862.pdf) · [核验](checks/R261200862.py) |
| II | [From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](reports/R261216865.md)<br>2612.16865v1 | 表 26 两行配对数采用不同的计数单位 | [PDF](papers/R261216865.pdf) · [核验](checks/R261216865.py) |
| II | [RePair: Mining Multi-Directional Regional Preferences from Imperfect Pairs](reports/R261224868.md)<br>2612.24868v2 | 表 5 中偏好强度加权一行的五项均分约为 0.532，表列 0.536 | [PDF](papers/R261224868.pdf) · [核验](checks/R261224868.py) |
| III | [EDCO: Dynamic Curriculum Orchestration for Domain-specific Large Language Model Fine-tuning](reports/R260103725.md)<br>2601.03725v1 | 38.70% 的适用范围写成了两个领域 | [PDF](papers/R260103725.pdf) · [核验](checks/R260103725.py) |
| III | [The Post-Training Dilemma: Why We Should Rethink the Sequential SFT-RL Paradigm](reports/R260107389.md)<br>2601.07389v3 | 表 1 的六行只有五种步数组合，附录另报了 7B 模型结果 | [PDF](papers/R260107389.pdf) · [核验](checks/R260107389.py) |
| III | [OVD: On-policy Verbal Distillation](reports/R260121968.md)<br>2601.21968v2 | 附录 D 对表 12 粗体数值的说明误指表 1 | [PDF](papers/R260121968.pdf) · [核验](checks/R260121968.py) |
| III | [Empowering Time Series Analysis with Large-Scale Multimodal Pretraining](reports/R260205646.md)<br>2602.05646v2 | 表 15 的两项基线平均绝对误差与四个时距的等权均值不符 | [PDF](papers/R260205646.pdf) · [核验](checks/R260205646.py) |
| III | [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](reports/R260210975.md)<br>2602.10975v1 | 表 11 的标题多列了一个比较对象 SWE-Bench | [PDF](papers/R260210975.pdf) · [核验](checks/R260210975.py) |
| III | [LifeBench: A Benchmark for Long-Horizon Multi-Source Memory](reports/R260303781.md)<br>2603.03781v1 | 正文把平均事件数写成了每位用户的固定总数 | [PDF](papers/R260303781.pdf) · [核验](checks/R260303781.py) |
| III | [SVDP: Training-Free Contextual Sparsity Predictors for Fast LLM Inference](reports/R260314110.md)<br>2603.14110v2 | 附录将假设 A.14 和备注 A.17 引为定理 | [PDF](papers/R260314110.pdf) · [核验](checks/R260314110.py) |
| III | [SJD-PAC: Accelerating Speculative Jacobi Decoding via Proactive Drafting and Adaptive Continuation](reports/R260318599.md)<br>2603.18599v2 | 三篇参考文献的作者姓名有误，另有一处页码不符 | [PDF](papers/R260318599.pdf) · [核验](checks/R260318599.py) |
| III | [ColorFLUX: A Structure-Color Decoupling Framework for Old Photo Colorization](reports/R260328162.md)<br>2603.28162v1 | 合成数据集的比较名单列了四项，导语写三项 | [PDF](papers/R260328162.pdf) · [核验](checks/R260328162.py) |
| III | [The GaoYao Benchmark: A Comprehensive Framework for Evaluating Multilingual and Multicultural Abilities of Large Language Models](reports/R260420225.md)<br>2604.20225v1 | 表 5 的“Top-10”栏每行只列出 7 至 9 个标签 | [PDF](papers/R260420225.pdf) · [核验](checks/R260420225.py) |
| III | [RLFTSim: Realistic and Controllable Multi-Agent Traffic Simulation via Reinforcement Learning Fine-Tuning](reports/R260519033.md)<br>2605.19033v1 | 两条不同编号的参考文献列出同一篇 ECCV 论文 | [PDF](papers/R260519033.pdf) · [核验](checks/R260519033.py) |
| III | [GenRecon: Bridging Generative Priors for Multi-View 3D Scene Reconstruction](reports/R260523888.md)<br>2605.23888v1 | 第 4.2 节小标题将 conditioning 拼成 contitioning | [PDF](papers/R260523888.pdf) · [核验](checks/R260523888.py) |
| III | [OffQ: Taming Structured Outliers in LLM Quantization by Offsetting](reports/R260607116.md)<br>2606.07116v1 | 表 1 列出 12 个模型，正文写成 10 个，DartQuant 的引文也指向另一篇论文 | [PDF](papers/R260607116.pdf) · [核验](checks/R260607116.py) |
| III | [Exposure Bias Can Alleviate Itself via Directional and Frequency Rectification in Flow Matching](reports/R260628226.md)<br>2606.28226v1 | 表 10 的训练次数说明没有涵盖 250k 一列 | [PDF](papers/R260628226.pdf) · [核验](checks/R260628226.py) |
| III | [Your Data Manifold is Secretly a Reward Model: Shell-LCC for Text-to-Video Generation](reports/R260630248.md)<br>2606.30248v2 | 仅用重建损失的结果在表 1 倒数第二行，正文指向末行 | [PDF](papers/R260630248.pdf) · [核验](checks/R260630248.py) |
| III | [ADAPT: Attention Dynamics Alignment with Preference Tuning for Faithful MLLMs](reports/R260631054.md)<br>2606.31054v1 | 五处附录引用在 v1 中找不到对应章节，图 5 还指向了另一处理阶段 | [PDF](papers/R260631054.pdf) · [核验](checks/R260631054.py) |
| III | [EmbodimentSemantic: A Spatial Scene-Graph Dataset and Benchmark for Vision-Language Models on Embodied Manipulation Trajectories](reports/R260700020.md)<br>2607.00020v1 | 表 2 与表 7 给同一任务编号配了不同场景 | [PDF](papers/R260700020.pdf) · [核验](checks/R260700020.py) |
| III | [DynActiveGS: Active Gaussian Splatting for Dynamic Scene Reconstruction](reports/R260801178.md)<br>2608.01178v2 | 第 5 页指向补充材料的算法号显示为两个问号 | [PDF](papers/R260801178.pdf) · [核验](checks/R260801178.py) |
| III | [Marigold V2: Revisiting Diffusion Transformers for Monocular Depth Estimation](reports/R260908084.md)<br>2609.08084v1 | 表 1 的四行结果在表注指定的 PPD 论文中找不到 | [PDF](papers/R260908084.pdf) · [核验](checks/R260908084.py) |
| III | [PRQuant: Permutation Residual Quantization for Low-Overhead Inference](reports/R260922106.md)<br>2609.22106v2 | 式（1）把 X 用在上投影和门控投影之前，段首却将它定义为下投影输入 | [PDF](papers/R260922106.pdf) · [核验](checks/R260922106.py) |
| III | [DimPO: Dimensionality Reduction for Attention using Preference Optimization](reports/R260932579.md)<br>2609.32579v1 | 表 4 的表题写 38%，行标写 40% | [PDF](papers/R260932579.pdf) · [核验](checks/R260932579.py) |
| III | [Spatial Grafting: Grounding 3D Features for Flow-Matching Robot Policies](reports/R260935249.md)<br>2609.35249v1 | 表 VIII 缺少正文承诺的 Spatial Forcing 逐任务成绩 | [PDF](papers/R260935249.pdf) · [核验](checks/R260935249.py) |
| III | [Beam Search as Test-Time Self-Distillation via Counterfactual Contexts](reports/R260937041.md)<br>2609.37041v1 | 表 6 把 α 的高低标签标反了 | [PDF](papers/R260937041.pdf) · [核验](checks/R260937041.py) |
| III | [Discrete Annotation, Continuous Preference: Rethinking Supervision for Accurate and Generalizable Aesthetic Image Cropping](reports/R261000582.md)<br>2610.00582v1 | 表 4 将可选一至三项的入选率写成了唯一最佳率 | [PDF](papers/R261000582.pdf) · [核验](checks/R261000582.py) |
| III | [Adaptive Look, Flexible Thought: Learning How and How Long to Think in Multimodal Reasoning](reports/R261015810.md)<br>2610.15810v1 | 表 1 两列的粗体和下划线没有按分数排名 | [PDF](papers/R261015810.pdf) · [核验](checks/R261015810.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](reports/R261024791.md)<br>2610.24791v3 | 两处消融分析对音频质量指标 AQ 的分类不一致 | [PDF](papers/R261024791.pdf) · [核验](checks/R261024791.py) |
| III | [DramaVQA: Probing Detailed Understanding of Ultra-Long TV Dramas](reports/R261100769.md)<br>2611.00769v2 | 表 4 的 DramaVQA-XL 人脸框数写有两个小数点 | [PDF](papers/R261100769.pdf) · [核验](checks/R261100769.py) |
| III | [IDs That Mean Something: A Hands-On Tutorial on Semantic IDs for Recommender Systems](reports/R261104140.md)<br>2611.04140v1 | 表 1 的 SIGIR 2024 教程引文指向另一篇综述 | [PDF](papers/R261104140.pdf) · [核验](checks/R261104140.py) |
| III | [VidUEU-Agent: A Data-Curation Agent for Multimodal Understanding, Editing, and Unified Tasks](reports/R261104418.md)<br>2611.04418v1 | 第 7 页的 compared 在行中被拆开，附录列出的 Average 也未见于表 2 | [PDF](papers/R261104418.pdf) · [核验](checks/R261104418.py) |
| III | [AscendInfraBench: Benchmarking Coding Agents for Full-Lifecycle LLM Infrastructure Engineering on Ascend NPUs](reports/R261203065.md)<br>2612.03065v1 | 附录 F 介绍运行记录时留下未解析的附录编号 | [PDF](papers/R261203065.pdf) · [核验](checks/R261203065.py) |
| III | [ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents](reports/R261203336.md)<br>2612.03336v1 | SWE-rebench 与 SWE-smith 的论文集年份均为 2025，参考文献写成了 2026 | [PDF](papers/R261203336.pdf) · [核验](checks/R261203336.py) |
| III | [Directed Multi-Relational GCNs for Premise Selection in Lean](reports/R261207376.md)<br>2612.07376v1 | Tree-based Search 在 Test-B 上的 Recall@5 和 F1@5 不能同时成立 | [PDF](papers/R261207376.pdf) · [核验](checks/R261207376.py) |
| III | [Propose-and-Refine: Multi-Turn LLM Routing for Long-Horizon Tasks with Virtual-Rollout MCTS](reports/R261234174.md)<br>2612.34174v1 | 第 8 页指向的表 11 缺少 SeqRouter 和 DialRouter 的分偏好结果 | [PDF](papers/R261234174.pdf) · [核验](checks/R261234174.py) |
