# AAAI 2026 · 华为署名论文逐篇复核

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

此批共收录 **53 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 1 |
| II · 局部实质问题 | 43 |
| III · 标注、引文或排印问题 | 9 |

## I · 主要结论须修正或补充条件

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| A010 | [Difficulty Is Not Enough: Curriculum Learning for LLMs Fine-tuning Must Consider Utility](reports/A010.md) | 同一组样本按公式与算法 1 打分，先后次序会反转 | [PDF](papers/A010.pdf) · [核验](checks/A010.py) |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| A004 | [Suit the Remedy to the Retriever: Interpretable Query Optimization with Retriever Preference Alignment for Vision-Language Retrieval.](reports/A004.md) | 式 (3) 的分母从 i = j 开始，首项温度未定义 | [PDF](papers/A004.pdf) · [核验](checks/A004.py) |
| A007 | [Length-Adaptive Interest Network for Balancing Long and Short Sequence Modeling in CTR Prediction.](reports/A007.md) | 第 6 页把最大 logloss 降幅写成 1.6%，表 3 和摘要给出 2.25% | [PDF](papers/A007.pdf) · [核验](checks/A007.py) |
| A009 | [DeepOR: A Deep Reasoning Foundation Model for Optimization Modeling.](reports/A009.md) | 更换基座后 EasyLP 准确率下降 0.5 个百分点，正文写成 0.3% | [PDF](papers/A009.pdf) · [核验](checks/A009.py) |
| A012 | [Efficient Reasoning for Large Reasoning Language Models via Certainty-Guided Reflection Suppression](reports/A012.md) | DEER 的平均压缩率高于所有分项，另有三处长度比无法从表中还原 | [PDF](papers/A012.pdf) · [核验](checks/A012.py) |
| A013 | [TDSS: Task Dynamic-Synergistic Skill Adaptation for Boosting Efficient and Scalable Multi-Task Learning in Dense Visual Prediction](reports/A013.md) | TDSS 的提升幅度在正文和表 1 不同，另有两行基线汇总超出舍入范围 | [PDF](papers/A013.pdf) · [核验](checks/A013.py) |
| A017 | [SemanticVLA: Semantic-Aligned Sparsification and Enhancement for Efficient Robotic Manipulation](reports/A017.md) | 式 (4) 的权重恒为 1/k，表 1 有两处名次倒置或错列 | [PDF](papers/A017.pdf) · [核验](checks/A017.py) |
| A018 | [SALR: Sparsity-Aware Low-Rank Representation for Efficient Fine-Tuning of Large Language Models](reports/A018.md) | 表 2 中 SALR 对 SparseLoRA 有一负一平，正文说所有组合都领先 | [PDF](papers/A018.pdf) · [核验](checks/A018.py) |
| A019 | [O-DisCo-Edit: Object Distortion Control for Unified Realistic Video Editing](reports/A019.md) | 扩图任务的 CLIP-T 低于 VideoPainter，未在所有指标上创纪录 | [PDF](papers/A019.pdf) · [核验](checks/A019.py) |
| A020 | [Dereflection Any Image with Diffusion Priors and Diversified Data](reports/A020.md) | 同一组 400 对测试图像对应两个场景数 | [PDF](papers/A020.pdf) · [核验](checks/A020.py) |
| A021 | [Boosting Cross-problem Generalization in Diffusion-Based Neural Combinatorial Solver via Inference Time Adaptation](reports/A021.md) | 按式 (2) 和定义 1、2，可行解上的对数项均无实数值 | [PDF](papers/A021.pdf) · [核验](checks/A021.py) |
| A022 | [GenVidBench: A 6-Million Benchmark for AI-Generated Video Detection](reports/A022.md) | 两张表的汇总分都无法用同一组非负权重还原 | [PDF](papers/A022.pdf) · [核验](checks/A022.py) |
| A023 | [Sparse Attention Across Multiple-Context KV Cache](reports/A023.md) | Llama 消融的比较方向写反，表 3 还有一处基线差值错误 | [PDF](papers/A023.pdf) · [核验](checks/A023.py) |
| A024 | [DuGI-MAE: Improving Infrared Mask Autoencoders via Dual-Domain Guidance](reports/A024.md) | 式 (3) 让频谱中心的增益最高，与选择性抑制中心的描述相反 | [PDF](papers/A024.pdf) · [核验](checks/A024.py) |
| A025 | [Drive-R1: Bridging Reasoning and Planning in VLMs for Autonomous Driving with Reinforcement Learning](reports/A025.md) | 24 次采样的碰撞指标在同一页有两个数值 | [PDF](papers/A025.pdf) · [核验](checks/A025.py) |
| A027 | [Don’t Start Over: A Cost-Effective Framework for Migrating Personalized Prompts Between LLMs](reports/A027.md) | Amazon 的 50 倍加速按 3 轮计算，实验设置写了 4 轮 | [PDF](papers/A027.pdf) · [核验](checks/A027.py) |
| A029 | [Goal-Oriented Time-Series Forecasting: Foundation Framework Design](reports/A029.md) | 表 1 有三处改进率与同组最低误差不符，八处粗体指向了较高的误差 | [PDF](papers/A029.pdf) · [核验](checks/A029.py) |
| A033 | [ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](reports/A033.md) | 同一句给出的两项令牌用量相除约为 273 倍，文中写作 250 倍 | [PDF](papers/A033.pdf) · [核验](checks/A033.py) |
| A034 | [YOLO-IOD: Towards Real Time Incremental Object Detection](reports/A034.md) | 表 1 的 GCD 与联合训练基线相差 10.5 点，表中写成 8.5 点 | [PDF](papers/A034.pdf) · [核验](checks/A034.py) |
| A036 | [EoH-S: Evolution of Heuristic Set Using LLMs for Automated Heuristic Design](reports/A036.md) | 表 2 不支持各规模最优性差距均缩小 50% 至 60% | [PDF](papers/A036.pdf) · [核验](checks/A036.py) |
| A037 | [A2Flow: Automating Agentic Workflow Generation via Self-Adaptive Abstraction Operators](reports/A037.md) | 把 HumanEval 列为唯一例外，与表 1 的六项排名不符 | [PDF](papers/A037.pdf) · [核验](checks/A037.py) |
| A039 | [Test-time Prompt Intervention](reports/A039.md) | 表 5 标作层数消融，表内却重复表 3 的 α 与全部 18 个分数 | [PDF](papers/A039.pdf) · [核验](checks/A039.py) |
| A041 | [Parameter-, Memory-, Time-Efficient Multi-Task Dense Vision Adaptation](reports/A041.md) | 表 5 的四个分项按式 (13) 得 7.84%，表中写为 8.70% | [PDF](papers/A041.pdf) · [核验](checks/A041.py) |
| A042 | [Harnessing Textual Semantic Priors for Knowledge Transfer and Refinement in CLIP-Driven Continual Learning](reports/A042.md) | 同一温度 τ′ 在两处写成 0.05 和 20.0，分类器消融的行号和增幅也不对应 | [PDF](papers/A042.pdf) · [核验](checks/A042.py) |
| A043 | [GraphCoT-VLA: A 3D Spatial-Aware Reasoning Vision-Language-Action Model for Robotic Manipulation with Ambiguous Instructions](reports/A043.md) | 表 3 不能把 18.33 个百分点的任务增益单独归给位姿图 | [PDF](papers/A043.pdf) · [核验](checks/A043.py) |
| A044 | [LangGPS: Language Separability Guided Data Pre-Selection for Joint Multilingual Instruction Tuning](reports/A044.md) | 表 1 的 KMC 均值与 DSIR 相对增益均超出舍入范围 | [PDF](papers/A044.pdf) · [核验](checks/A044.py) |
| A045 | [MMMamba: A Versatile Cross-Modal in Context Fusion Framework for Pan-Sharpening and Zero-Shot Image Enhancement](reports/A045.md) | GF2 全分辨率的三项指标均有其他方法更优 | [PDF](papers/A045.pdf) · [核验](checks/A045.py) |
| A046 | [PocketLLM: Ultimate Compression of Large Language Models via Meta Networks](reports/A046.md) | 两张表的四个五任务准确率均值与所列分项不符 | [PDF](papers/A046.pdf) · [核验](checks/A046.py) |
| A049 | [MIDB: Multilingual Instruction Data Booster for Enhancing Cultural Equality in Multilingual Instruction Synthesis](reports/A049.md) | 人工评价胜出分数最高为 1.88，正文写成 1.72 | [PDF](papers/A049.pdf) · [核验](checks/A049.py) |
| A051 | [PLaST: Towards Paralinguistic-aware Speech Translation](reports/A051.md) | 西班牙语 Global 的增益是 2.8，日语 Directional 的增益超出正文上限 | [PDF](papers/A051.pdf) · [核验](checks/A051.py) |
| A052 | [Deploying Atmospheric and Oceanic AI Models on Chinese Hardware and Framework: Migration Strategies, Performance Optimization and Analysis](reports/A052.md) | Ascend 910b 的 FP16 算力和内存在正文与配置表中不同 | [PDF](papers/A052.pdf) · [核验](checks/A052.py) |
| A053 | [MemGuide: Intent-Driven Memory Selection for Goal-Oriented Multi-Session LLM Agents](reports/A053.md) | GPT-4o-mini 的两个人工评价均值和图 4 的消融差值均与分项不符 | [PDF](papers/A053.pdf) · [核验](checks/A053.py) |
| A061 | [Explore How to Inject Beneficial Noise in MLLMs](reports/A061.md) | 表 6 与表 2 对调了两组方法的参数占比和平均分 | [PDF](papers/A061.pdf) · [核验](checks/A061.py) |
| A065 | [Augmentation-invariant Learning Strategy via Data Augmentation for Improving Model Generalization](reports/A065.md) | 按表 1 九个数据集等权复算，AILS 比 ADA 和 DDPM 的均值高 8.42 个百分点 | [PDF](papers/A065.pdf) · [核验](checks/A065.py) |
| A066 | [SFedHIFI: Fire Rate-Based Heterogeneous Information Fusion for Spiking Federated Learning](reports/A066.md) | 表 1 有 7 个分组未胜过全部基线，FedProx 的一项均值也算错 | [PDF](papers/A066.pdf) · [核验](checks/A066.py) |
| A067 | [Personalize Before Retrieve: LLM-based Personalized Query Expansion for User-Centric Retrieval](reports/A067.md) | 表 1 的 CoT 汇总 N@5 高于三个检索器中最高的一项 | [PDF](papers/A067.pdf) · [核验](checks/A067.py) |
| A069 | [ViCToR: Improving Visual Comprehension via Token Reconstruction for Pretraining LMMs](reports/A069.md) | 贡献段把相对 LLaVA-NeXT-8B 的最大提升写成 5.8%，表 1 的 MMStar 提升为 10.4 个百分点 | [PDF](papers/A069.pdf) · [核验](checks/A069.py) |
| A070 | [Efficiently Seeking Flat Minima for Better Generalization in Fine-Tuning Large Language Models and Beyond](reports/A070.md) | EFMLoRA 的平均分领先，但未在表 2 每个数据集上取得最高分 | [PDF](papers/A070.pdf) · [核验](checks/A070.py) |
| A074 | [EssayBench: Evaluating Large Language Models in Multi-Genre Chinese Essay Writing](reports/A074.md) | DeepSeek-V3 的议论文评分加权后两项相关系数均下降，另有 p 值印为 1.43 | [PDF](papers/A074.pdf) · [核验](checks/A074.py) |
| A075 | [Visual Bridge: Universal Visual Perception Representations Generating](reports/A075.md) | KITTI 上相对 DICEPTION 的 δ₁ 增幅约为 3.81%，正文写成 4.8% | [PDF](papers/A075.pdf) · [核验](checks/A075.py) |
| A076 | [LookFlow: Training-Free and Efficient High-Resolution Image Synthesis via Dynamic Lookahead Guidance Flow](reports/A076.md) | LookFlow 在 18 个画质比较中有 7 项未居首 | [PDF](papers/A076.pdf) · [核验](checks/A076.py) |
| AX38631 | [REACTION: Parameter-Efficient Learning for Recommendation](reports/AX38631.md) | 表 5、6 列 Criteo 和 UGC，正文却写成 Avazu 和 Criteo | [PDF](papers/AX38631.pdf) · [核验](checks/AX38631.py) |
| AX40393 | [A Principle-Driven Adaptive Policy for Group Cognitive Stimulation Dialogue for Elderly with Cognitive Impairment](reports/AX40393.md) | 表 1 真实训练集的助手词元数、计数与平均长度不相容 | [PDF](papers/AX40393.pdf) · [核验](checks/AX40393.py) |
| AX40732 | [RICo: Refined In-Context Contribution for Automatic Instruction-Tuning Data Selection](reports/AX40732.md) | LLaMA2-7B 的 0.65 分增益在 1% 数据行，正文写为 5% | [PDF](papers/AX40732.pdf) · [核验](checks/AX40732.py) |

## III · 标注、引文或排印问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| A014 | [Breaking the Trade-Off Between Faithfulness and Expressiveness for Large Language Models](reports/A014.md) | 表 5 将去掉动态权重的配置列为 B，正文却称为 A | [PDF](papers/A014.pdf) · [核验](checks/A014.py) |
| A031 | [Discovering Decoupled Function Modules in Large Language Models](reports/A031.md) | 三处补充材料引用仍显示问号 | [PDF](papers/A031.pdf) · [核验](checks/A031.py) |
| A032 | [SAM2MOT: A Novel Paradigm of Multi-Object Tracking by Segmentation](reports/A032.md) | UAVDT 的 IDF1 在两表均为 79.3，正文写成 79.4，DeepSORT 误引玉米种子分类论文 | [PDF](papers/A032.pdf) · [核验](checks/A032.py) |
| A035 | [Few-step Flow for 3D Generation via Marginal-Data Transport Distillation](reports/A035.md) | 2 × 2 步延迟在图 2 为 0.84 秒，在摘要和表 1 为 0.94 秒 | [PDF](papers/A035.pdf) · [核验](checks/A035.py) |
| A040 | [Promptus: Can Prompt Streaming Replace Video Streaming](reports/A040.md) | 严重失真帧占比下降 89.3 和 91.7 个百分点，文中以百分号表示 | [PDF](papers/A040.pdf) · [核验](checks/A040.py) |
| A050 | [PFAvatar: Pose-Fusion 3D Personalized Avatar Reconstruction from Real-World Outfit-of-the-Day Photos](reports/A050.md) | 基线段将 AvatarBooth 引向 Break-A-Scene | [PDF](papers/A050.pdf) · [核验](checks/A050.py) |
| A055 | [Mixture of Ranks with Degradation-Aware Routing for One-Step Real-World Image Super-Resolution](reports/A055.md) | 同一页的 MANIQA 指标两次写成 MANIOA | [PDF](papers/A055.pdf) · [核验](checks/A055.py) |
| A057 | [Multi-Metric Preference Alignment for Generative Speech Restoration](reports/A057.md) | 表 1 的五处相似度粗体标在对齐前，图例却写成对齐后改善 | [PDF](papers/A057.pdf) · [核验](checks/A057.py) |
| AX40204 | [Adaptive Theory of Mind for LLM-based Multi-Agent Coordination](reports/AX40204.md) | 算法 2 观察 t−1 时刻的动作，却在比较时用 t | [PDF](papers/AX40204.pdf) · [核验](checks/AX40204.py) |
