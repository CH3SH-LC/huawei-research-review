# EMNLP 2026 · 论文复核

[English index](index.en.md) · [核验方法与范围](VERIFY.md) · [原文来源和指纹](sources.csv)

逐篇核对登记论文和通过录播题名补查的出版论文，仅列出作者明确署名华为单位且问题有据可查的版本。各篇报告附完整原文。下列数量只描述本次核对的样本，不代表全会的问题比例。

**主会** 核对 44 篇，列出 29 篇 ｜ **Findings** 核对 40 篇，列出 31 篇 ｜ **产业轨** 核对 6 篇，列出 4 篇 ｜ **系统演示** 核对 1 篇，列出 0 篇

一级涉及主要结论或核心方法，须结合报告所列条件阅读。二级影响局部结果或解读。三级为引文、标签或排印问题。每篇只按最重一项列一次。复核不推断动机或研究不端。

## 主会 · 29

### 二级 · 局部实质问题 (28)

| 复核报告 | 论文 | 完整原文 |
|---|---|---|
| [图 5 平均首词加速约 1.60 倍，代码补全首位也标错](reports/536.md) | [A3: Attention-Aware Accurate KV Cache Fusion for Fast Large Language Model Serving](https://aclanthology.org/2026.emnlp-main.113/) | [PDF](originals/536.pdf) |
| [四组总准确率均低于简单组和困难组](reports/275.md) | [AgentCollab: A Self-Evaluation-Driven Collaboration Paradigm for Efficient LLM Agents](https://aclanthology.org/2026.emnlp-main.2400/) | [PDF](originals/275.pdf) |
| [三项计算量均值为 0.25 倍，另有一组测速无法还原主表](reports/277.md) | [AsymSpec: Context-Asymmetric Speculative Decoding for Agentic LLMs](https://aclanthology.org/2026.emnlp-main.2311/) | [PDF](originals/277.pdf) |
| [四组吞吐量的最高倍率约 2.53，达不到正文的 2.66](reports/322.md) | [Beyond Tokens: Semantic-Aware Speculative Decoding for Efficient Inference by Probing Internal States](https://aclanthology.org/2026.emnlp-main.123/) | [PDF](originals/322.pdf) |
| [RLVR 的四个数学分项等权平均为 42.94%](reports/293.md) | [Confidence Before Answering: A Paradigm Shift for Efficient LLM Uncertainty Estimation](https://aclanthology.org/2026.emnlp-main.1057/) | [PDF](originals/293.pdf) |
| [按 20 个子领域还原的平均长度少 237 个词元，等权复算还改变模型名次](reports/154.md) | [DocFollow: A Hierarchical Fine-Grained Constraints Following Benchmark in Long Contexts for LLMs](https://aclanthology.org/2026.emnlp-main.261/) | [PDF](originals/154.pdf) |
| [原模型的均分可由前八项得到，计入第九项后降至 67.14](reports/127.md) | [E3-Pruner: Towards Efficient, Economical, and Effective Layer Pruning for Large Language Models](https://aclanthology.org/2026.emnlp-main.38/) | [PDF](originals/127.pdf) |
| [按对话均值反推，共指链总数的两个范围至少相差 1,628 条](reports/263.md) | [Evaluating Coreference Consistency in Chinese-to-English Dialogue Translation](https://aclanthology.org/2026.emnlp-main.2056/) | [PDF](originals/263.pdf) |
| [GPT-4o 的理解均分低列 8.425 分，按表示汇总时出现相近的平均偏差](reports/131.md) | [HyperGVL: Benchmarking and Improving Large Vision-Language Models in Hypergraph Understanding and Reasoning](https://aclanthology.org/2026.emnlp-main.1901/) | [PDF](originals/131.pdf) |
| [表 6 加速倍数用的基线与同表速度不符，最快一行也超过精度预算](reports/134.md) | [JuDi: Revisiting Judge Decoding from First Principles via Training-Free Distributional Divergence](https://aclanthology.org/2026.emnlp-main.150/) | [PDF](originals/134.pdf) |
| [综合均分领先，分指标和英译法结果有例外](reports/239.md) | [Loong: A Human-Like Long Document Translation Agent with Observe-and-Act Adaptive Context Selection](https://aclanthology.org/2026.emnlp-main.329/) | [PDF](originals/239.pdf) |
| [两条外部基线的九项均值分别应为 31.40 和 32.03](reports/357.md) | [LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://aclanthology.org/2026.emnlp-main.2160/) | [PDF](originals/357.pdf) |
| [ALFWorld 的 All 列不能用统一的任务权重还原](reports/Nemnlp-main.2221.md) | [MemWM: Memory-Augmented Text-Based World Model](https://aclanthology.org/2026.emnlp-main.2221/) | [PDF](originals/Nemnlp-main.2221.pdf) |
| [四项词元数的等权均值是 2.02，统一改权重也无法解释表 2](reports/238.md) | [Multi-Block Diffusion Language Models](https://aclanthology.org/2026.emnlp-main.1971/) | [PDF](originals/238.pdf) |
| [逐步汇总剩余长度时，LMSYS 的均值约为 577.86](reports/1182.md) | [OUTLETS: Output-Length Prediction from Speculative Decoding Backbones](https://aclanthology.org/2026.emnlp-main.366/) | [PDF](originals/1182.pdf) |
| [节时约 68.6%，效率公式也不能单独保证性能不降](reports/415.md) | [PRISM: Self-Pruning Intrinsic Selection Method for Training-Free Multimodal Data Selection](https://aclanthology.org/2026.emnlp-main.633/) | [PDF](originals/415.pdf) |
| [Quest 的总分高于所有难度组，也高于所有长度组](reports/332.md) | [PRKV: Page Restructured KV Cache for High Accuracy and Efficiency LLM Generation](https://aclanthology.org/2026.emnlp-main.100/) | [PDF](originals/332.pdf) |
| [V* 总分相差一道题，足以改变一项消融的读法](reports/191.md) | [Reflect to Inform: Boosting Multimodal Reasoning via Information-Gain-Driven Verification](https://aclanthology.org/2026.emnlp-main.1193/) | [PDF](originals/191.pdf) |
| [常规回答的准确率下限少算了无限制暴露设置](reports/336.md) | [Reinforcement Learning with Robust Rubric Rewards](https://aclanthology.org/2026.emnlp-main.2554/) | [PDF](originals/336.pdf) |
| [访问预算降至四分之一后，Seer 在两个底座上各赢一项对照](reports/139.md) | [Seer: Efficient KV Cache Management for LLM Acceleration via Mitigating Semantic Search Inefficiency](https://aclanthology.org/2026.emnlp-main.1852/) | [PDF](originals/139.pdf) |
| [Ming-UniAudio 内容编辑成功率与 600 条样本的直接计数不符](reports/Nemnlp-main.1151.md) | [SpeechEditBench: A Bilingual Multi-Attribute Benchmark for Instruction-Guided Speech Editing](https://aclanthology.org/2026.emnlp-main.1151/) | [PDF](originals/Nemnlp-main.1151.pdf) |
| [GSM8K 解码加速约 5.69 倍，BBH 均值差超过两项标准差之和](reports/105.md) | [Survival-Guided Length Control for Efficient Diffusion Language Models](https://aclanthology.org/2026.emnlp-main.17/) | [PDF](originals/105.pdf) |
| [八项准确率完全相同，平均列却相差 2.9 分](reports/129.md) | [Switch Attention: Towards Dynamic and Fine-grained Hybrid Transformers](https://aclanthology.org/2026.emnlp-main.2079/) | [PDF](originals/129.pdf) |
| [Qwen-3 的参数量在实验段为 4B，检查点链接为 8B](reports/535.md) | [TopoAlign: A Framework for Aligning Code to Math via Topological Decomposition](https://aclanthology.org/2026.emnlp-main.512/) | [PDF](originals/535.pdf) |
| [将附录同协议的 MIRIX 纳入后，领先幅度为 18.0 个百分点](reports/290.md) | [TSHMem: A Temporal-Semantic Hierarchical Memory Graph for Long-Term Conversational Agents](https://aclanthology.org/2026.emnlp-main.1034/) | [PDF](originals/290.pdf) |
| [英俄词级评测的一行 F1 高于精确率与召回率允许的上界](reports/25.md) | [Unlocking Fine-Grained Translation Quality Estimation in LRMs through Mutually Boosting Implicit and Explicit Reasoning](https://aclanthology.org/2026.emnlp-main.671/) | [PDF](originals/25.pdf) |
| [三次评分一致率的最大增幅为 0.89 个百分点](reports/355.md) | [Visual Preference Optimization with Rubric Rewards](https://aclanthology.org/2026.emnlp-main.2552/) | [PDF](originals/355.pdf) |
| [视频任务的两项相对增幅换用了开启思考的基线](reports/120.md) | [Why Thinking Hurts: Diagnosing and Rectifying Linguistic Inertia in Large Language Models for Recommendation](https://aclanthology.org/2026.emnlp-main.2424/) | [PDF](originals/120.pdf) |

### 三级 · 引文、标签或排印 (1)

| 复核报告 | 论文 | 完整原文 |
|---|---|---|
| [UniSonate 的参数规模有 1.30B 和 1.34B 两种标注](reports/340.md) | [UNISON: A Unified Sound Generation and Editing Framework via Deep LLM Fusion](https://aclanthology.org/2026.emnlp-main.2015/) | [PDF](originals/340.pdf) |

## Findings · 31

### 二级 · 局部实质问题 (28)

| 复核报告 | 论文 | 完整原文 |
|---|---|---|
| [InternVL3-8B 的 A 组均分高于全部四个分项](reports/585.md) | [AdaC-GRPO: Towards Mastering Long-Horizon Visual Sudoku Puzzles via Adaptive Curriculum Learning](https://aclanthology.org/2026.findings-emnlp.2255/) | [PDF](originals/585.pdf) |
| [图 2 的来源分布比总图数多 200 张](reports/609.md) | [Ancient-Bench: A Comprehensive Multi-millennial, Multi-medium, and Multi-script Benchmark for Ancient Chinese Artifact Text Recognition](https://aclanthology.org/2026.findings-emnlp.1758/) | [PDF](originals/609.pdf) |
| [按阶段占比复算，仅含最终答案的轨迹应超过 79%](reports/581.md) | [ASTER: Agentic Scaling with Tool-integrated Extended Reasoning](https://aclanthology.org/2026.findings-emnlp.1704/) | [PDF](originals/581.pdf) |
| [两行总词元数与输入输出分项相差上千](reports/629.md) | [Collaborative OS of Multi-Agent Systems](https://aclanthology.org/2026.findings-emnlp.1716/) | [PDF](originals/629.pdf) |
| [主题写作的 ROUGE-1 上，完整版在三个版本中排末位](reports/612.md) | [CoSteer: Collaborative Decoding-Time Personalization via Local Delta Steering](https://aclanthology.org/2026.findings-emnlp.1834/) | [PDF](originals/612.pdf) |
| [内容多样性最高分归属与表 2 不符](reports/630.md) | [DeepDiver-DR: Empowering LLMs for Deep Research via Specialized Multi-Agent Collaboration](https://aclanthology.org/2026.findings-emnlp.1154/) | [PDF](originals/630.pdf) |
| [两类题的准确率无法由 900 道题单次计分得到](reports/588.md) | [DramaSearch: Benchmarking Multimodal Searching Agent in Ultra-Long TV Dramas](https://aclanthology.org/2026.findings-emnlp.1313/) | [PDF](originals/588.pdf) |
| [公开训练脚本中标为 KL 的正则项在两分布相同时仍为正](reports/628.md) | [Entropy-KL Divergence-based Token Masking: A Novel Approach for Selective Fine-tuning of Large Language Models](https://aclanthology.org/2026.findings-emnlp.233/) | [PDF](originals/628.pdf) |
| [图 5 中高情商互动的八轮得分低于单轮](reports/583.md) | [From Empathy to Personalized Empathy: Adapting Empathetic Strategies to Individual Users](https://aclanthology.org/2026.findings-emnlp.2227/) | [PDF](originals/583.pdf) |
| [表 16 的平均位宽和激活字节恢复率给出相反排序](reports/623.md) | [GNMR: Runtime Stability Control for Low-Precision Large Language Model Training](https://aclanthology.org/2026.findings-emnlp.1810/) | [PDF](originals/623.pdf) |
| [按表 1，Gnosis 领先两项基准，正文写成三项](reports/589.md) | [Gnosis Deepsearch: Structured Search Space Navigation for Complex QA](https://aclanthology.org/2026.findings-emnlp.2164/) | [PDF](originals/589.pdf) |
| [LongDocURL 的延迟比较把 100 DPI 的准确率配给了 70 DPI](reports/584.md) | [InSight-doc: Agentic Visual Perception for Long-Document Understanding](https://aclanthology.org/2026.findings-emnlp.1151/) | [PDF](originals/584.pdf) |
| [四组方差分析的残差自由度与所列样本量不合](reports/610.md) | [InsightChain: Optimized Chain-of-Insight Analytics for LLM-driven Data Visualization](https://aclanthology.org/2026.findings-emnlp.771/) | [PDF](originals/610.pdf) |
| [算法 1 对负的对数概率加权和再次取对数](reports/632.md) | [Knowledge Bias in LLM-based Sequential Recommendation: Characteristics, Persistence, and Mitigation](https://aclanthology.org/2026.findings-emnlp.324/) | [PDF](originals/632.pdf) |
| [消融表唯一落后的项目是角色一致性，正文写成了词汇多样性](reports/606.md) | [MCL: Meta-Collaborative Learning for Generalized Personalized Dialogue Generation](https://aclanthology.org/2026.findings-emnlp.1856/) | [PDF](originals/606.pdf) |
| [首次成功次数只给出概率估计，不能保证逐题的 KL 下界](reports/598.md) | [Mining or Synthesis? Rethinking Exploration Efficiency in Iterative Alignment of Mathematical Reasoning](https://aclanthology.org/2026.findings-emnlp.1097/) | [PDF](originals/598.pdf) |
| [式（20）把视觉位置的权重平方上界当成了 1](reports/587.md) | [Not All Tokens See Equally: Perception-Grounded Policy Optimization for Large Vision-Language Models](https://aclanthology.org/2026.findings-emnlp.1612/) | [PDF](originals/587.pdf) |
| [两张表列明取九类宏平均，结果却与九项 F1 不符](reports/15.md) | [PRISM: Multidimensional Safety Risk Detection and Measurement Beyond Superficial Compliance for LLMs](https://aclanthology.org/2026.findings-emnlp.1627/) | [PDF](originals/15.pdf) |
| [按固定题数和三次二元评分复算，表 1 有 83 格无法还原](reports/578.md) | [Prompting to Prompt: Meta-Template Learning for Transferable Prompt Optimization](https://aclanthology.org/2026.findings-emnlp.58/) | [PDF](originals/578.pdf) |
| [算法 1 可在最后一次推测未核验时返回](reports/634.md) | [PV-Decoding: Progressive Verification Decoding with Decode Gating for Diffusion Language Models](https://aclanthology.org/2026.findings-emnlp.2228/) | [PDF](originals/634.pdf) |
| [公开 Top 训练清单与表 2 的任务和仓库覆盖数不同](reports/633.md) | [Quality, Not Just Outcome: A Structural Scoring Framework for Selecting Coding-Agent Trajectories for Supervised Fine-Tuning](https://aclanthology.org/2026.findings-emnlp.2264/) | [PDF](originals/633.pdf) |
| [表 10 的纠错示例用南北延伸解释经度跨度](reports/571.md) | [RUBAS: Rubric-Based Reinforcement Learning for Agent Safety](https://aclanthology.org/2026.findings-emnlp.1282/) | [PDF](originals/571.pdf) |
| [ToolACE 和 SAP 的平均依赖链长度超过图示比例允许的上界](reports/590.md) | [SAP: State-Guided Data Synthesis with Argument Provenance for Multi-Turn Tool Use](https://aclanthology.org/2026.findings-emnlp.1013/) | [PDF](originals/590.pdf) |
| [4K 长度下数字检索未达到正文声称的满分](reports/608.md) | [Sparsity in Linear Attention Models: Bregman Testing Time Learning](https://aclanthology.org/2026.findings-emnlp.2246/) | [PDF](originals/608.pdf) |
| [推荐复现命令按测试集 F1 选取检查点](reports/624.md) | [TCHV: Type-Conditioned Hypothesis Verification for Multimodal Named Entity Recognition](https://aclanthology.org/2026.findings-emnlp.1945/) | [PDF](originals/624.pdf) |
| [HarmfulQA 的三行综合胜负数与双项同时胜出规则不相容](reports/599.md) | [Trust Your Guide Only When Certain: Uncertainty-Aware Sparse Alignment at Inference Time](https://aclanthology.org/2026.findings-emnlp.391/) | [PDF](originals/599.pdf) |
| [目标转换对照组在图 8 为 44%，正文为 13.6%](reports/677.md) | [TurnFlow: Benchmarking User-State Reasoning in Multi-Turn LLM Agents via Scene-Guided User Simulation](https://aclanthology.org/2026.findings-emnlp.825/) | [PDF](originals/677.pdf) |
| [7B 基线的四项均分少列 1 分](reports/622.md) | [UniCAR-RL: Seeing Better before Thinking Deeper in Visual Mathematics](https://aclanthology.org/2026.findings-emnlp.1882/) | [PDF](originals/622.pdf) |

### 三级 · 引文、标签或排印 (3)

| 复核报告 | 论文 | 完整原文 |
|---|---|---|
| [图中的四个话语单元在树形示例里只写出三个](reports/611.md) | [Knowing but Not Doing: Discourse-level Constraints Adherence of Large Language Models](https://aclanthology.org/2026.findings-emnlp.1083/) | [PDF](originals/611.pdf) |
| [验证集三类合计比所列总数少 100 条](reports/586.md) | [Mem-ABC: Attitude-Aware Agent Memory for Personalized Question Answering](https://aclanthology.org/2026.findings-emnlp.1678/) | [PDF](originals/586.pdf) |
| [同一评分提示词给出两套不同的指标](reports/676.md) | [VizRAG: Enhancing Retrieval-Augmented Generation with Hypergraph Visualization](https://aclanthology.org/2026.findings-emnlp.1518/) | [PDF](originals/676.pdf) |

## 产业轨 · 4

### 二级 · 局部实质问题 (4)

| 复核报告 | 论文 | 完整原文 |
|---|---|---|
| [全局批量可整除仍不能保证算法 1 每个桶都能取满](reports/607.md) | [FlowTrain: Flow-Based Decoupled Training for Industrial-Grade Vision-Language Models](https://aclanthology.org/2026.emnlp-industry.101/) | [PDF](originals/607.pdf) |
| [复合查询的坏例降幅在四类查询中并非最大](reports/579.md) | [Inventory-Grounded Policy-Level Optimization for Training-Free AI Search](https://aclanthology.org/2026.emnlp-industry.7/) | [PDF](originals/579.pdf) |
| [融合条件会剔除编辑距离总和最小的候选，后验分母另需假设](reports/675.md) | [PrismAlign: Prior-Steered Multi-View VLM Alignment for Hallucination-Robust Table OCR](https://aclanthology.org/2026.emnlp-industry.181/) | [PDF](originals/675.pdf) |
| [所链公开版本列出 371 组表格，少于文中宣布的 2,220 组](reports/631.md) | [TeleTables: A Benchmark for Evaluating LLM Understanding of Tables in Technical Standards](https://aclanthology.org/2026.emnlp-industry.103/) | [PDF](originals/631.pdf) |
