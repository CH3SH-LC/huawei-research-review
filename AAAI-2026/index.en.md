# AAAI 2026 · Review of Huawei-affiliated papers

[中文索引](README.md)　·　[Repository](../README.md)　·　[Verification](VERIFY.md)　·　[Bilingual data](confirmed.csv)　·　[Sources and hashes](sources.csv)

This release contains **53 papers**. Each lists a Huawei affiliation in the byline and has at least one issue verifiable from the supplied evidence. Each paper counts once at its highest supported tier.

The findings concern specific published statements. They do not establish intent or misconduct. Screening continues. The included count cannot estimate a venue-wide or institution-wide issue rate.

| Tier | Papers |
|---|---:|
| I · A main claim needs revision or qualification | 1 |
| II · Local substantive issue | 43 |
| III · Label, citation or typographical issue | 9 |

## I · A main claim needs revision or qualification

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| A010 | [Difficulty Is Not Enough: Curriculum Learning for LLMs Fine-tuning Must Consider Utility](reports/A010.md) | The equations and Algorithm 1 can put the same two samples in opposite orders | [PDF](papers/A010.pdf) · [Code](checks/A010.py) |

## II · Local substantive issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| A004 | [Suit the Remedy to the Retriever: Interpretable Query Optimization with Retriever Preference Alignment for Vision-Language Retrieval.](reports/A004.md) | The denominator in Eq. (3) starts at an undefined temperature | [PDF](papers/A004.pdf) · [Code](checks/A004.py) |
| A007 | [Length-Adaptive Interest Network for Balancing Long and Short Sequence Modeling in CTR Prediction.](reports/A007.md) | Page 6 caps the logloss reduction at 1.6% while Table 3 and the abstract give 2.25% | [PDF](papers/A007.pdf) · [Code](checks/A007.py) |
| A009 | [DeepOR: A Deep Reasoning Foundation Model for Optimization Modeling.](reports/A009.md) | EasyLP accuracy falls by 0.5 percentage points after the base model change, against 0.3% in the text | [PDF](papers/A009.pdf) · [Code](checks/A009.py) |
| A012 | [Efficient Reasoning for Large Reasoning Language Models via Certainty-Guided Reflection Suppression](reports/A012.md) | DEER’s mean reduction exceeds every component and three reductions do not follow from the lengths | [PDF](papers/A012.pdf) · [Code](checks/A012.py) |
| A013 | [TDSS: Task Dynamic-Synergistic Skill Adaptation for Boosting Efficient and Scalable Multi-Task Learning in Dense Visual Prediction](reports/A013.md) | The prose and Table 1 disagree on TDSS’s gain, and two baseline totals fall outside rounding bounds | [PDF](papers/A013.pdf) · [Code](checks/A013.py) |
| A017 | [SemanticVLA: Semantic-Aligned Sparsification and Enhancement for Efficient Robotic Manipulation](reports/A017.md) | Equation (4) gives uniform weights and Table 1 misranks two entries | [PDF](papers/A017.pdf) · [Code](checks/A017.py) |
| A018 | [SALR: Sparsity-Aware Low-Rank Representation for Efficient Fine-Tuning of Large Language Models](reports/A018.md) | SALR trails SparseLoRA once and ties once despite a claim covering every model and benchmark | [PDF](papers/A018.pdf) · [Code](checks/A018.py) |
| A019 | [O-DisCo-Edit: Object Distortion Control for Unified Realistic Video Editing](reports/A019.md) | Outpainting falls short of VideoPainter on CLIP-T despite the claim of records on every metric | [PDF](papers/A019.pdf) · [Code](checks/A019.py) |
| A020 | [Dereflection Any Image with Diffusion Priors and Diversified Data](reports/A020.md) | Two scene counts for the 400 test pairs | [PDF](papers/A020.pdf) · [Code](checks/A020.py) |
| A021 | [Boosting Cross-problem Generalization in Diffusion-Based Neural Combinatorial Solver via Inference Time Adaptation](reports/A021.md) | The logarithm has no real value on feasible solutions under Eq. (2) or Definitions 1 and 2 | [PDF](papers/A021.pdf) · [Code](checks/A021.py) |
| A022 | [GenVidBench: A 6-Million Benchmark for AI-Generated Video Detection](reports/A022.md) | Neither summary column admits common nonnegative weights | [PDF](papers/A022.pdf) · [Code](checks/A022.py) |
| A023 | [Sparse Attention Across Multiple-Context KV Cache](reports/A023.md) | The Llama ablation reverses the stated direction and Table 3 miscalculates a baseline difference | [PDF](papers/A023.pdf) · [Code](checks/A023.py) |
| A024 | [DuGI-MAE: Improving Infrared Mask Autoencoders via Dual-Domain Guidance](reports/A024.md) | Equation (3) gives maximum gain at the spectral centre despite the stated selective suppression there | [PDF](papers/A024.pdf) · [Code](checks/A024.py) |
| A025 | [Drive-R1: Bridging Reasoning and Planning in VLMs for Autonomous Driving with Reinforcement Learning](reports/A025.md) | Two collision values for 24 rollouts on the same page | [PDF](papers/A025.pdf) · [Code](checks/A025.py) |
| A027 | [Don’t Start Over: A Cost-Effective Framework for Migrating Personalized Prompts Between LLMs](reports/A027.md) | The Amazon 50× speedup uses three epochs while the training setup specifies four | [PDF](papers/A027.pdf) · [Code](checks/A027.py) |
| A029 | [Goal-Oriented Time-Series Forecasting: Foundation Framework Design](reports/A029.md) | Three improvements in Table 1 disagree with the smallest errors, and eight best-result marks point to larger errors | [PDF](papers/A029.pdf) · [Code](checks/A029.py) |
| A033 | [ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](reports/A033.md) | The stated token counts imply a factor of about 273 where the text gives 250 | [PDF](papers/A033.pdf) · [Code](checks/A033.py) |
| A034 | [YOLO-IOD: Towards Real Time Incremental Object Detection](reports/A034.md) | Table 1 gives an 8.5-point gap for GCD where the joint-training comparison yields 10.5 | [PDF](papers/A034.pdf) · [Code](checks/A034.py) |
| A036 | [EoH-S: Evolution of Heuristic Set Using LLMs for Automated Heuristic Design](reports/A036.md) | Table 2 does not support a 50% to 60% gap reduction at every problem size | [PDF](papers/A036.pdf) · [Code](checks/A036.py) |
| A037 | [A2Flow: Automating Agentic Workflow Generation via Self-Adaptive Abstraction Operators](reports/A037.md) | The HumanEval exception conflicts with all six rankings in Table 1 | [PDF](papers/A037.pdf) · [Code](checks/A037.py) |
| A039 | [Test-time Prompt Intervention](reports/A039.md) | Table 5 labels a layer-count study but repeats the α header and all 18 scores from Table 3 | [PDF](papers/A039.pdf) · [Code](checks/A039.py) |
| A041 | [Parameter-, Memory-, Time-Efficient Multi-Task Dense Vision Adaptation](reports/A041.md) | Table 5 gives 8.70% where its four components yield 7.84% under Eq. (13) | [PDF](papers/A041.pdf) · [Code](checks/A041.py) |
| A042 | [Harnessing Textual Semantic Priors for Knowledge Transfer and Refinement in CLIP-Driven Continual Learning](reports/A042.md) | The same τ′ is set to 0.05 and 20.0, and the classifier ablation cites mismatched rows and gains | [PDF](papers/A042.pdf) · [Code](checks/A042.py) |
| A043 | [GraphCoT-VLA: A 3D Spatial-Aware Reasoning Vision-Language-Action Model for Robotic Manipulation with Ambiguous Instructions](reports/A043.md) | The 18.33-point task gain in Table 3 cannot be attributed to the pose graph alone | [PDF](papers/A043.pdf) · [Code](checks/A043.py) |
| A044 | [LangGPS: Language Separability Guided Data Pre-Selection for Joint Multilingual Instruction Tuning](reports/A044.md) | The KMC mean and DSIR relative gain in Table 1 exceed rounding bounds | [PDF](papers/A044.pdf) · [Code](checks/A044.py) |
| A045 | [MMMamba: A Versatile Cross-Modal in Context Fusion Framework for Pan-Sharpening and Zero-Shot Image Enhancement](reports/A045.md) | Other methods lead each of the three full-resolution GF2 metrics | [PDF](papers/A045.pdf) · [Code](checks/A045.py) |
| A046 | [PocketLLM: Ultimate Compression of Large Language Models via Meta Networks](reports/A046.md) | Four five-task accuracy means disagree with the displayed components | [PDF](papers/A046.pdf) · [Code](checks/A046.py) |
| A049 | [MIDB: Multilingual Instruction Data Booster for Enhancing Cultural Equality in Multilingual Instruction Synthesis](reports/A049.md) | Human evaluation scores reach 1.88 while the text gives an upper limit of 1.72 | [PDF](papers/A049.pdf) · [Code](checks/A049.py) |
| A051 | [PLaST: Towards Paralinguistic-aware Speech Translation](reports/A051.md) | Spanish Global improves by 2.8 and Japanese Directional exceeds the stated upper bound | [PDF](papers/A051.pdf) · [Code](checks/A051.py) |
| A052 | [Deploying Atmospheric and Oceanic AI Models on Chinese Hardware and Framework: Migration Strategies, Performance Optimization and Analysis](reports/A052.md) | Ascend 910b FP16 throughput and memory differ between prose and configuration table | [PDF](papers/A052.pdf) · [Code](checks/A052.py) |
| A053 | [MemGuide: Intent-Driven Memory Selection for Goal-Oriented Multi-Session LLM Agents](reports/A053.md) | Two GPT-4o-mini human evaluation means and the ablation changes in Figure 4 disagree with their components | [PDF](papers/A053.pdf) · [Code](checks/A053.py) |
| A061 | [Explore How to Inject Beneficial Noise in MLLMs](reports/A061.md) | Parameter shares and mean scores switch between pairs of methods in Tables 2 and 6 | [PDF](papers/A061.pdf) · [Code](checks/A061.py) |
| A065 | [Augmentation-invariant Learning Strategy via Data Augmentation for Improving Model Generalization](reports/A065.md) | Equal weighting in Table 1 puts AILS 8.42 points above the mean of ADA and DDPM | [PDF](papers/A065.pdf) · [Code](checks/A065.py) |
| A066 | [SFedHIFI: Fire Rate-Based Heterogeneous Information Fusion for Spiking Federated Learning](reports/A066.md) | Seven Table 1 settings fail to beat every baseline and one FedProx mean is incorrect | [PDF](papers/A066.pdf) · [Code](checks/A066.py) |
| A067 | [Personalize Before Retrieve: LLM-based Personalized Query Expansion for User-Centric Retrieval](reports/A067.md) | The CoT summary N@5 in Table 1 exceeds the highest of the three retriever scores | [PDF](papers/A067.pdf) · [Code](checks/A067.py) |
| A069 | [ViCToR: Improving Visual Comprehension via Token Reconstruction for Pretraining LMMs](reports/A069.md) | The contributions cap gains at 5.8% while MMStar rises by 10.4 points over LLaVA-NeXT-8B | [PDF](papers/A069.pdf) · [Code](checks/A069.py) |
| A070 | [Efficiently Seeking Flat Minima for Better Generalization in Fine-Tuning Large Language Models and Beyond](reports/A070.md) | EFMLoRA leads on average but does not lead every dataset in Table 2 | [PDF](papers/A070.pdf) · [Code](checks/A070.py) |
| A074 | [EssayBench: Evaluating Large Language Models in Multi-Genre Chinese Essay Writing](reports/A074.md) | Both weighted correlations fall for DeepSeek-V3 on argumentative essays, and one p-value is printed as 1.43 | [PDF](papers/A074.pdf) · [Code](checks/A074.py) |
| A075 | [Visual Bridge: Universal Visual Perception Representations Generating](reports/A075.md) | The KITTI δ₁ gain over DICEPTION is about 3.81% against 4.8% reported | [PDF](papers/A075.pdf) · [Code](checks/A075.py) |
| A076 | [LookFlow: Training-Free and Efficient High-Resolution Image Synthesis via Dynamic Lookahead Guidance Flow](reports/A076.md) | LookFlow falls short of first place on seven of 18 image quality comparisons | [PDF](papers/A076.pdf) · [Code](checks/A076.py) |
| AX38631 | [REACTION: Parameter-Efficient Learning for Recommendation](reports/AX38631.md) | Tables 5 and 6 name Criteo and UGC while the text names Avazu and Criteo | [PDF](papers/AX38631.pdf) · [Code](checks/AX38631.py) |
| AX40393 | [A Principle-Driven Adaptive Policy for Group Cognitive Stimulation Dialogue for Elderly with Cognitive Impairment](reports/AX40393.md) | Assistant token total, count and mean length are incompatible in the real training column | [PDF](papers/AX40393.pdf) · [Code](checks/AX40393.py) |
| AX40732 | [RICo: Refined In-Context Contribution for Automatic Instruction-Tuning Data Selection](reports/AX40732.md) | The LLaMA2-7B gain of 0.65 points is reported at 1% in the table and 5% in the text | [PDF](papers/AX40732.pdf) · [Code](checks/AX40732.py) |

## III · Label, citation or typographical issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| A014 | [Breaking the Trade-Off Between Faithfulness and Expressiveness for Large Language Models](reports/A014.md) | Table 5 labels the dynamic-weight ablation B while the text calls it A | [PDF](papers/A014.pdf) · [Code](checks/A014.py) |
| A031 | [Discovering Decoupled Function Modules in Large Language Models](reports/A031.md) | Three supplementary section references still show question marks | [PDF](papers/A031.pdf) · [Code](checks/A031.py) |
| A032 | [SAM2MOT: A Novel Paradigm of Multi-Object Tracking by Segmentation](reports/A032.md) | Both UAVDT tables give IDF1 of 79.3 against 79.4 in prose, and DeepSORT cites maize seed classification | [PDF](papers/A032.pdf) · [Code](checks/A032.py) |
| A035 | [Few-step Flow for 3D Generation via Marginal-Data Transport Distillation](reports/A035.md) | The 2 × 2 latency is 0.84 seconds in Figure 2 and 0.94 in the abstract and Table 1 | [PDF](papers/A035.pdf) · [Code](checks/A035.py) |
| A040 | [Promptus: Can Prompt Streaming Replace Video Streaming](reports/A040.md) | The severe-distortion share falls by 89.3 and 91.7 percentage points, printed as percentages | [PDF](papers/A040.pdf) · [Code](checks/A040.py) |
| A050 | [PFAvatar: Pose-Fusion 3D Personalized Avatar Reconstruction from Real-World Outfit-of-the-Day Photos](reports/A050.md) | The baseline paragraph cites Break-A-Scene for AvatarBooth | [PDF](papers/A050.pdf) · [Code](checks/A050.py) |
| A055 | [Mixture of Ranks with Degradation-Aware Routing for One-Step Real-World Image Super-Resolution](reports/A055.md) | MANIQA appears twice as MANIOA on the same page | [PDF](papers/A055.pdf) · [Code](checks/A055.py) |
| A057 | [Multi-Metric Preference Alignment for Generative Speech Restoration](reports/A057.md) | Five bold similarity scores precede alignment despite the Table 1 legend describing improvements after alignment | [PDF](papers/A057.pdf) · [Code](checks/A057.py) |
| AX40204 | [Adaptive Theory of Mind for LLM-based Multi-Agent Coordination](reports/AX40204.md) | Algorithm 2 observes the partner action at t−1 but compares against t | [PDF](papers/AX40204.pdf) · [Code](checks/AX40204.py) |
