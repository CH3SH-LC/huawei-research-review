# ICLR 2026 华为署名论文复核

[English index](index.en.md) · [仓库首页](../README.md) · [中文合订本](reports-zh.pdf) · [双语摘要](summary.pdf) · [复算说明](VERIFY.md) · [题录与来源](sources.csv)

2026 年 12 月 28 日复核。90 篇，2,545 页。表格中的编号是内部复核号。点击问题标题查看双语报告和原文截图，点击 PDF 查阅完整定稿。若 GitHub 无法预览大文件，请下载原文件或打开 ICLR 题录。

每篇只计一次。一级的 4 篇中，358 号须限定比较条件。二级 81 篇的局部问题尚不足以推翻主结论，三级 5 篇仅涉及标签、引文或排印。已排除无署名和证据不足的记录。本批不代表全部 ICLR 论文，未据此认定学术不端。

[一级 4](#tier1) · [二级 81](#tier2) · [三级 5](#tier3) · [筛选和定级依据](#criteria) · [双语清单](confirmed.csv)

<a id="tier1"></a>

## 一级 · 主要结论须改写或限定条件

| 编号 | 论文与问题报告 | 原文 |
|---:|---|---|
| [118](reports/118.md) | [自动缩放依赖的更新上界存在反例](reports/118.md)<br>MOSS: Efficient and Accurate FP8 LLM Training with Microscaling and Automatic Scaling | [PDF](papers/118.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/86e280063b321f3babc606ecc5224cd9-Abstract-Conference.html) |
| [272](reports/272.md) | [电路规模降幅混入了一项深度降幅](reports/272.md)<br>A Hierarchical Circuit Symbolic Discovery Framework for Efficient Logic Optimization | [PDF](papers/272.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/97a3ee31ab7108ad3fa5fe96d042e20b-Abstract-Conference.html) |
| [358](reports/358.md) | [主表成绩与参考信号列一致，换成预测信号后两项胜负变化](reports/358.md)<br>Reasoning Scaffolding: Distilling the Flow of Thought from LLMs | [PDF](papers/358.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8248b1ded388fcdbbd121bcdfea3068c-Abstract-Conference.html) |
| [484](reports/484.md) | [两档缓存预算的榜首反转](reports/484.md)<br>Why Attention Patterns Exist: A Unifying Temporal Perspective Analysis | [PDF](papers/484.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5f3ebdc66dd46b217cbcc7e21c6ef156-Abstract-Conference.html) |

<a id="tier2"></a>

## 二级 · 局部实质问题

| 编号 | 论文与问题报告 | 原文 |
|---:|---|---|
| [11](reports/11.md) | [每日取四个时次，公式却平均 24 项](reports/11.md)<br>TianQuan-S2S: A Subseasonal-to-Seasonal Global Weather Model via Incorporate Climatology State | [PDF](papers/11.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ad15848baa3932c0d2deabf0e11d1dcd-Abstract-Conference.html) |
| [88](reports/88.md) | [节省时间和满意度差值都被高报](reports/88.md)<br>V2P-Bench: Evaluating Video-Language Understanding with Visual Prompts for Better Human-Model Interaction | [PDF](papers/88.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2f23bf7068a2f45afa285353894fb5b0-Abstract-Conference.html) |
| [89](reports/89.md) | [长度降幅与精度变化口径有误](reports/89.md)<br>Making Slow Thinking Faster: Compressing LLM Chain-of-Thought via Step Entropy | [PDF](papers/89.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/40b2844d3c1451a90e0afb193bd735fc-Abstract-Conference.html) |
| [95](reports/95.md) | [两项消融的损失对调](reports/95.md)<br>AutoTool: Automatic Scaling of Tool-Use Capabilities in RL via Decoupled Entropy Constraints | [PDF](papers/95.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/65ea878cb90b440e8b4cd34fe0959914-Abstract-Conference.html) |
| [96](reports/96.md) | [加速倍数与时延比不符](reports/96.md)<br>Astraea: A Token-wise Acceleration Framework for Video Diffusion Transformers | [PDF](papers/96.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/921ac785fa9edc73cacaf2664f43d234-Abstract-Conference.html) |
| [97](reports/97.md) | [两次列出的 I2V 分数与官方计分规则不符](reports/97.md)<br>Pusa V1.0: Unlocking Temporal Control in Pretrained Video Diffusion Models via Vectorized Timestep Adaptation | [PDF](papers/97.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b4091655e0bb335d99dac69925ca8cc-Abstract-Conference.html) |
| [98](reports/98.md) | [摘要给出的最低降幅过高](reports/98.md)<br>Influence without Confounding: Causal Discovery from Temporal Data with Long-term Carry-over Effects | [PDF](papers/98.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4a1c2df5dbab3845f6c7a6ae14d8171c-Abstract-Conference.html) |
| [103](reports/103.md) | [时延和显存开销比例不符](reports/103.md)<br>Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes | [PDF](papers/103.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a72796cf8d02f11e8a0269cedb0af6fc-Abstract-Conference.html) |
| [104](reports/104.md) | [开启检索的结果被归到关闭检索](reports/104.md)<br>Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents | [PDF](papers/104.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6010a57158b77359f5f531d9af69181c-Abstract-Conference.html) |
| [106](reports/106.md) | [对求解器的两项相对降幅低报](reports/106.md)<br>Constraint Matters: Multi-Modal Representation for Reducing Mixed-Integer Linear programming | [PDF](papers/106.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/25dd41a34a3fee27ca94ebd34186d22c-Abstract-Conference.html) |
| [107](reports/107.md) | [表中第一层已超过所说的上限](reports/107.md)<br>Semantic Parallelism: Redefining Efficient MoE Inference via Model-Data Co-Scheduling | [PDF](papers/107.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f0552f14388d95b19740dee809f5cad1-Abstract-Conference.html) |
| [108](reports/108.md) | [同一 BLINK 总分出现两个值](reports/108.md)<br>UniUGG: Unified 3D Understanding and Generation via Geometric-Semantic Encoding | [PDF](papers/108.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/58a81d782953f8df6b4c7f2a79d11695-Abstract-Conference.html) |
| [110](reports/110.md) | [文字使用了另一条基线的分数](reports/110.md)<br>Uncertainty-Aware Gaussian Map for Vision-Language Navigation | [PDF](papers/110.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cd830afc6208a346e4ec5caf1b08b4b4-Abstract-Conference.html) |
| [111](reports/111.md) | [训练量与所引作者说明不符](reports/111.md)<br>CauKer: Classification Time Series Foundation Models Can Be Pretrained on Synthetic Data | [PDF](papers/111.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/702b67152ec4435795f681865b67999c-Abstract-Conference.html) |
| [112](reports/112.md) | [重算后两条外部基线次序互换](reports/112.md)<br>FreqKV: Key-Value Compression in Frequency Domain for Context Window Extension | [PDF](papers/112.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ac4c13a5c6ec1bba68c9ce1d908321d2-Abstract-Conference.html) |
| [113](reports/113.md) | [准确率没有随难度逐级下降](reports/113.md)<br>Panoptic Pairwise Distortion Graph | [PDF](papers/113.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9dfcc83c01e94d02c751c47517855c9f-Abstract-Conference.html) |
| [114](reports/114.md) | [首帧复制与逐帧切块产生不同输入](reports/114.md)<br>RelayFormer: A Unified Local-Global Attention Framework for Scalable Image and Video Manipulation Localization | [PDF](papers/114.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/908f03779b5b063413fbf0247a46a403-Abstract-Conference.html) |
| [116](reports/116.md) | [细粒度任务均分与分项冲突](reports/116.md)<br>GranViT: A Fine-Grained Vision Model For Autoregressive Multimodal Large Language Models | [PDF](papers/116.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/38ebeb3362055f8ba98b35c395e04e70-Abstract-Conference.html) |
| [117](reports/117.md) | [两种电路搜索方法的平均耗时倒置](reports/117.md)<br>Evolving Graph Structured Programs for Circuit Generation with Large Language Models | [PDF](papers/117.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3b6d138cdbc217ba3c05bd71ee9a33fd-Abstract-Conference.html) |
| [119](reports/119.md) | [两行分差超过每一项的差距](reports/119.md)<br>FlexiVoice: Enabling Flexible Style Control in Zero-Shot TTS with Natural Language Instructions | [PDF](papers/119.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ce5f18eba5e5e9c7c166062300c677c3-Abstract-Conference.html) |
| [122](reports/122.md) | [保留率增益归给了另一种方法](reports/122.md)<br>Equilibrium Language Models | [PDF](papers/122.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6041ba59d44d7d1c150334b8bb02497c-Abstract-Conference.html) |
| [126](reports/126.md) | [两行人评分数超过调和平均上界](reports/126.md)<br>ViMo: A Generative Visual GUI World Model for App Agents | [PDF](papers/126.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/beb0f70e479c495f1903ffdea40adef6-Abstract-Conference.html) |
| [128](reports/128.md) | [把 285 个子领域写成了题数](reports/128.md)<br>Boosting Multi-Domain Reasoning of LLMs via Curvature-Guided Policy Optimization | [PDF](papers/128.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f0bb0cc7cd2a027cff5f237f28def7eb-Abstract-Conference.html) |
| [133](reports/133.md) | [请求时长下降 33.38%，文中写成 50.10%](reports/133.md)<br>TrimR: Verifier-based Training-Free Thinking Trimming for Efficient Test-Time Scaling | [PDF](papers/133.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1eeacdf8770e6dd5164cdeec8bcfa8cc-Abstract-Conference.html) |
| [145](reports/145.md) | [吞吐量之比为 1.42，表列 1.47](reports/145.md)<br>Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM | [PDF](papers/145.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6cdd4ce9330025967dd1ed0bed3010f5-Abstract-Conference.html) |
| [146](reports/146.md) | [移除激活与权重分解的影响次序相反](reports/146.md)<br>Metis: Training LLMs with FP4 Quantization | [PDF](papers/146.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7740c0dc79dc282a29384ceb9d3b2408-Abstract-Conference.html) |
| [148](reports/148.md) | [成功率和深度误差的改进幅度有误](reports/148.md)<br>BideDPO: Conditional Image Generation with Simultaneous Text and Condition Alignment | [PDF](papers/148.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/58cb483be90d31f9afea3a9e992a2abe-Abstract-Conference.html) |
| [155](reports/155.md) | [主表有不及基线的配置](reports/155.md)<br>Mathesis: Towards Formal Theorem Proving from Natural Languages | [PDF](papers/155.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/93d5797656d3e70dca7535160a1458f3-Abstract-Conference.html) |
| [169](reports/169.md) | [同一项检验用了两个显著性阈值](reports/169.md)<br>Adaptive Rollout Allocation for Online Reinforcement Learning with Verifiable Rewards | [PDF](papers/169.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/dc62cd4ec77f3bbec8e6245d0bd91d08-Abstract-Conference.html) |
| [180](reports/180.md) | [分类 F1 存在反例，附录命题也不成立](reports/180.md)<br>PerFit: Exploring Personalization Shifts in Representation Space of LLMs | [PDF](papers/180.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7a1ac10ea9d98178a389c7fbb3575567-Abstract-Conference.html) |
| [230](reports/230.md) | [去除更新后的最大降幅只有 33.74%](reports/230.md)<br>Following the Navigation: Enhancing Small Language Models Contextual Reasoning with LLM Guidance | [PDF](papers/230.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ea8c9cd935dc62e0288bbf33a15e65e9-Abstract-Conference.html) |
| [231](reports/231.md) | [每车片段数推不出数据卡总量](reports/231.md)<br>Battery Fault: A Comprehensive Dataset and Benchmark for Battery Fault Diagnosis | [PDF](papers/231.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d781fa5f639bf2caf728a68e9678362-Abstract-Conference.html) |
| [237](reports/237.md) | [按题数加权得不到所列总平均长度](reports/237.md)<br>VisuRiddles: Fine-grained Perception is a Primary Bottleneck for Multimodal Large Language Models in Abstract Visual Reasoning | [PDF](papers/237.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/dc970c91c0a82c6e4cb3c4af7bff5388-Abstract-Conference.html) |
| [240](reports/240.md) | [对 KD 的增益用了 SFT 作基线](reports/240.md)<br>Latent-Guided Reasoning: Empowering Small LLMs with Large-Model Thinking | [PDF](papers/240.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6958e9d0f5a76d54ff97da8c45f4d52e-Abstract-Conference.html) |
| [243](reports/243.md) | [纯语言模型的榜首写错](reports/243.md)<br>A Benchmark for Deep Information Synthesis | [PDF](papers/243.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6b8c452854757ef263007bdac4096733-Abstract-Conference.html) |
| [248](reports/248.md) | [摘要低报最大增益，采样数也不一致](reports/248.md)<br>Pushing Test-Time Scaling Limits of Deep Search with Asymmetric Verification | [PDF](papers/248.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/bc26087d3f82e62044fc77752e86737e-Abstract-Conference.html) |
| [249](reports/249.md) | [去掉原位删除后均值是 84.6%](reports/249.md)<br>DreamOn: Diffusion Language Models For Code Infilling Beyond Fixed-size Canvas | [PDF](papers/249.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7c020dd308d7413b5078686723b2f857-Abstract-Conference.html) |
| [250](reports/250.md) | [六组 F1 超过同口径的上界](reports/250.md)<br>Contextual and Seasonal LSTMs for Time Series Anomaly Detection | [PDF](papers/250.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/761c3284ee4859bff3c7e5d9299a45ee-Abstract-Conference.html) |
| [251](reports/251.md) | [五项中仅一项在第三轮达到最高值](reports/251.md)<br>Discern Truth from Falsehood: Reducing Over-Refusal via Contrastive Refinement | [PDF](papers/251.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/45a30141c6719e9cfedfb51f1c665a37-Abstract-Conference.html) |
| [252](reports/252.md) | [Urban100 有三格落后于对照](reports/252.md)<br>Pixel to Gaussian: Ultra-Fast Continuous Super-Resolution with 2D Gaussian Modeling | [PDF](papers/252.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/94ccfdb2ca14f33a86a0b9b7d0c1bfb1-Abstract-Conference.html) |
| [253](reports/253.md) | [表中乘积多算一倍](reports/253.md)<br>SemHiTok: A Unified Image Tokenizer via Semantic-Guided Hierarchical Codebook for Multimodal Understanding and Generation | [PDF](papers/253.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/49ffa271264808cf500ea528ed8ec9b3-Abstract-Conference.html) |
| [254](reports/254.md) | [相对最强对照只高 1.56 分](reports/254.md)<br>From Verifiable Dot to Reward Chain: Harnessing Verifiable Reference-based Rewards for Reinforcement Learning of Open-ended Generation | [PDF](papers/254.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1be5bc25d50895ee656b8c2d9eb89d6a-Abstract-Conference.html) |
| [255](reports/255.md) | [五维评审说明与六维提示冲突](reports/255.md)<br>QuRL: Rubrics As Judge For Open-Ended Question Answering | [PDF](papers/255.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aef34c770664d06eabdfebc5d3d58a9c-Abstract-Conference.html) |
| [257](reports/257.md) | [两块前缀的占比超过 99%](reports/257.md)<br>DualMap: Enabling Both Cache Affinity and Load Balancing for Distributed LLM Serving | [PDF](papers/257.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/475f7a3a807cee549684e367d1fa13a0-Abstract-Conference.html) |
| [261](reports/261.md) | [1.70 个百分点写成 7.70](reports/261.md)<br>PPE: Positional Preservation Embedding for Token Compression in Multimodal Large Language Models | [PDF](papers/261.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6e73c39cc428c7d264d9820319f31e79-Abstract-Conference.html) |
| [268](reports/268.md) | [图中两根柱的次序与表中相反](reports/268.md)<br>LouisKV: Efficient KV Cache Retrieval for Long Input-Output Sequences | [PDF](papers/268.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6b241c515433caae3051266668d808b7-Abstract-Conference.html) |
| [271](reports/271.md) | [百万条事实的存储比例少算两个数量级](reports/271.md)<br>Scaling Knowledge Editing in LLMs to 100,000 Facts with Neural KV Database | [PDF](papers/271.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/73cadd87a4070ad4d836e9cacac22670-Abstract-Conference.html) |
| [273](reports/273.md) | [明细支持 95.43 秒，正文为 91.46 秒](reports/273.md)<br>Towards a Foundation Model for Crowdsourced Label Aggregation | [PDF](papers/273.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e9e1a0abc1a5b19a4aeb80dab19c82ae-Abstract-Conference.html) |
| [279](reports/279.md) | [一个熵阈值不能保证逐点最优](reports/279.md)<br>Evoking User Memory: Personalizing LLM via Recollection-Familiarity Adaptive Retrieval | [PDF](papers/279.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/58f2612e86e2671432499017d049fcb0-Abstract-Conference.html) |
| [281](reports/281.md) | [逐城合计比正文少 268 家酒店](reports/281.md)<br>ChinaTravel: An Open-Ended Travel Planning Benchmark with Compositional Constraint Validation for Language Agents | [PDF](papers/281.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9b01c4a7d3fc49875dad3c13848bcd9e-Abstract-Conference.html) |
| [291](reports/291.md) | [平均绝对偏差漏掉零值项](reports/291.md)<br>Dynamic Early Exit in Reasoning Models | [PDF](papers/291.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8df90a1440ce782d1f5607b7a38f2531-Abstract-Conference.html) |
| [294](reports/294.md) | [主表四项增益超过正文的 7 分上限](reports/294.md)<br>Efficient Reasoning with Balanced Thinking | [PDF](papers/294.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/21c426323068204f4199c490d730e88e-Abstract-Conference.html) |
| [299](reports/299.md) | [腐蚀误差实际升高，文字却称降低](reports/299.md)<br>Optimizing Data Augmentation through Bayesian Model Selection | [PDF](papers/299.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a9168f1c54e5147027f1e8cf83e1a775-Abstract-Conference.html) |
| [303](reports/303.md) | [绝对偏差 0.79 超过所列上限 0.6](reports/303.md)<br>FreeKV: Boosting KV Cache Retrieval for Efficient LLM Inference | [PDF](papers/303.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5137e40ee586c4f1fc3615cf8cee4f87-Abstract-Conference.html) |
| [305](reports/305.md) | [逐人计算的平均增益为 15.93%](reports/305.md)<br>Toward Enhancing Representation Learning in Federated Multi-Task Settings | [PDF](papers/305.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d7cb1dec1258b187bf27d7d02073aeb-Abstract-Conference.html) |
| [315](reports/315.md) | [分布外增益应为 0.69 dB](reports/315.md)<br>UniRestorer: Universal Image Restoration via Adaptively Estimating Image Degradation at Proper Granularity | [PDF](papers/315.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/04fb0ea2010694af12735724a601a3b4-Abstract-Conference.html) |
| [316](reports/316.md) | [两项体育题增益少算约 10 个百分点](reports/316.md)<br>MMSearch-Plus: Benchmarking Provenance-Aware Search for Multimodal Browsing Agents | [PDF](papers/316.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7291251c42879a93141d1340a96c6a22-Abstract-Conference.html) |
| [318](reports/318.md) | [64 个词元时相对保留率均分不符](reports/318.md)<br>Nüwa: Mending the Spatial Integrity Torn by VLM Token Pruning | [PDF](papers/318.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a46156bd3579c3b268108ea6aca71d13-Abstract-Conference.html) |
| [321](reports/321.md) | [四个零样本均分与分项不符](reports/321.md)<br>Highly Efficient and Effective LLMs with Multi-Boolean Architectures | [PDF](papers/321.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/07d6332ae36730707fddddba736d7b6c-Abstract-Conference.html) |
| [325](reports/325.md) | [三种基线的随机种子数写成两个版本](reports/325.md)<br>Principled Fast and Meta Knowledge Learners for Continual Reinforcement Learning | [PDF](papers/325.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2230ffcd5da10015ce0c6ce588fc2936-Abstract-Conference.html) |
| [327](reports/327.md) | [一千零九十万输出被写成超过一亿](reports/327.md)<br>From Single to Multi-Granularity: Toward Long-Term Memory Association and Selection of Conversational Agents | [PDF](papers/327.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/93e444b4a1a64815631c3c74977ee200-Abstract-Conference.html) |
| [329](reports/329.md) | [学习率、退火步数和模型维数有两套写法](reports/329.md)<br>Variational Autoencoding Discrete Diffusion with Enhanced Dimensional Correlations Modeling | [PDF](papers/329.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/41c700448b16c2de14dab63c817f90ef-Abstract-Conference.html) |
| [331](reports/331.md) | [跨基准的全项上升和排序不变均有反例](reports/331.md)<br>ProofFlow: A Dependency Graph Approach to Faithful Proof Autoformalization | [PDF](papers/331.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5fce5198dbf92d5ff45f74504431e2ff-Abstract-Conference.html) |
| [362](reports/362.md) | [加粗数值落后对照 16 个百分点](reports/362.md)<br>Prompt and Parameter Co-Optimization for Large Language Models | [PDF](papers/362.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/bd92debabb5e6eb881ef81d88e0f22ae-Abstract-Conference.html) |
| [365](reports/365.md) | [二十个评分相同，可训练参数量却不同](reports/365.md)<br>Task-Adaptive Parameter-Efficient Fine-Tuning for Weather Foundation Models | [PDF](papers/365.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4e6219cc3913fd508dbd7f3f6d90cd4e-Abstract-Conference.html) |
| [367](reports/367.md) | [白化分析中的严格上界被超过](reports/367.md)<br>TD-MoE: Tensor Decomposition for MoE Models | [PDF](papers/367.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fc8ee7c7ab5b5f6b1615045dfb617ed6-Abstract-Conference.html) |
| [373](reports/373.md) | [三种对照方法的跨模型平均值有误](reports/373.md)<br>Quant-dLLM: Post-Training Extreme Low-Bit Quantization for Diffusion Large Language Models | [PDF](papers/373.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/805da7ef883245cb35e012cc179a5f6f-Abstract-Conference.html) |
| [376](reports/376.md) | [两个空间任务的增益写反](reports/376.md)<br>OmniEVA: Embodied Versatile Planner via Task-Adaptive 3D-Grounded and Embodiment-aware Reasoning | [PDF](papers/376.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7b122d0a0dcb1a86ffa25ccba154652b-Abstract-Conference.html) |
| [381](reports/381.md) | [答案为 F 不一定表示以上皆非](reports/381.md)<br>InSight-o3: Empowering Multimodal Foundation Models with Generalized Visual Search | [PDF](papers/381.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d194e6b365e2cca61170445f25412122-Abstract-Conference.html) |
| [396](reports/396.md) | [算法给出 8 块，三视图至少需要 9 块](reports/396.md)<br>SpatialViz-Bench: A Cognitively-Grounded Benchmark for Diagnosing Spatial Visualization in MLLMs | [PDF](papers/396.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4e889e581d4a6f2be932c6f65e7792a8-Abstract-Conference.html) |
| [412](reports/412.md) | [两项相对增益未按最强基线计算](reports/412.md)<br>HierLoc: Hyperbolic Entity Embeddings for Hierarchical Visual Geolocation | [PDF](papers/412.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d61819e9b4a607b8448de762235148c4-Abstract-Conference.html) |
| [416](reports/416.md) | [同一模型的参数量相差十倍](reports/416.md)<br>Video-LevelGauge: Investigating Contextual Positional Bias in Video Language Models. | [PDF](papers/416.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4c2a220d89b4f88222222b46d9de1495-Abstract-Conference.html) |
| [449](reports/449.md) | [两处零增益都应为 40 个百分点](reports/449.md)<br>AtlasKV: Augmenting LLMs with Billion-Scale Knowledge Graphs in 20GB VRAM | [PDF](papers/449.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ca92ff06d973ece92cecc561757d500e-Abstract-Conference.html) |
| [450](reports/450.md) | [匹配专家数后，MATH 存在下降](reports/450.md)<br>Balancing the Experts: Unlocking LoRA-MoE for GRPO via Mechanism-Aware Rewards | [PDF](papers/450.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f403d7240d8a5b5335e60635ea2e975-Abstract-Conference.html) |
| [451](reports/451.md) | [重算后最强外部基线换位](reports/451.md)<br>Expert Merging: Model Merging with Unsupervised Expert Alignment and Importance-Guided Layer Chunking | [PDF](papers/451.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/24dbe8babeca9f372712bbf19dd3584e-Abstract-Conference.html) |
| [452](reports/452.md) | [两个引理都有一维反例](reports/452.md)<br>OptMerge: Unifying Multimodal LLM Capabilities and Modalities via Model Merging | [PDF](papers/452.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/64741c1e80cc3bbed205b1c2b040dfa8-Abstract-Conference.html) |
| [485](reports/485.md) | [准确率均值印为 458.48](reports/485.md)<br>PASER: Post-Training Data Selection for Efficient Pruned Large Language Model Recovery | [PDF](papers/485.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/180d2acb13633fe78688d0d2347c731f-Abstract-Conference.html) |
| [486](reports/486.md) | [增幅与相对零样本的差值有误](reports/486.md)<br>DRIFT: Decompose, Retrieve, Illustrate, then Formalize Theorems | [PDF](papers/486.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0bbd925eb7aa0c260236f5e47de0fe15-Abstract-Conference.html) |
| [544](reports/544.md) | [两个前缀时，两项误差反而更高](reports/544.md)<br>\$\\textbf{Re}^{2}\$: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving | [PDF](papers/544.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/63b6f5737c100ee1d8c902fb00cd5c29-Abstract-Conference.html) |
| [1061](reports/1061.md) | [累计阈值取前缀，投影取尾部](reports/1061.md)<br>Spectral Attention Steering for Prompt Highlighting | [PDF](papers/1061.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/32ddf8ee55540539eb46083cd72361e8-Abstract-Conference.html) |
| [1529](reports/1529.md) | [公式的插入位置差一个符号](reports/1529.md)<br>Beyond Masks: Efficient, Flexible Diffusion Language Models via Deletion-Insertion Processes | [PDF](papers/1529.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a886eb099223bcbdbd65bc52c852fd61-Abstract-Conference.html) |

<a id="tier3"></a>

## 三级 · 标注、引文或排印错误

| 编号 | 论文与问题报告 | 原文 |
|---:|---|---|
| [339](reports/339.md) | [引言的模型规模上限少列约 30 亿](reports/339.md)<br>Not All Models Suit Expert Offloading: On Local Routing Consistency of Mixture-of-Expert Models | [PDF](papers/339.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6a7a2238da2b755e6dc1dbe278c60c2a-Abstract-Conference.html) |
| [342](reports/342.md) | [同一模型在两页分属开源组和闭源组](reports/342.md)<br>HardcoreLogic: Challenging Large Reasoning Models with Long-tail Logic Puzzle Games | [PDF](papers/342.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/817c0ed5303e396e803d6a972f83c475-Abstract-Conference.html) |
| [360](reports/360.md) | [法线图消融应指向表 6](reports/360.md)<br>ComGS: Efficient 3D Object-Scene Composition via Surface Octahedral Probes | [PDF](papers/360.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/236264ac647eef86b41991d53452fd0b-Abstract-Conference.html) |
| [440](reports/440.md) | [iTransformer 的引文和年份有误](reports/440.md)<br>MMPD: Diverse Time Series Forecasting via Multi-Mode Patch Diffusion Loss | [PDF](papers/440.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/be7b70477c8fca697f14b1dbb1c086d1-Abstract-Conference.html) |
| [1474](reports/1474.md) | [同一列两个不同值同时标为最佳](reports/1474.md)<br>ATGen: Adversarial Reinforcement Learning for Test Case Generation | [PDF](papers/1474.pdf) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2026/hash/eed25c037bc08afcbefab6f7a6b700e0-Abstract-Conference.html) |

<a id="criteria"></a>

## 从旧报告到本轮结论

| 原分类 | 无署名 | 一级 | 二级 | 三级 | 四级 | 旧报告数 |
|---|---:|---:|---:|---:|---:|---:|
| 报告内容冲突 | 12 | 2 | 50 | 5 | 11 | 80 |
| 实质疑点 | 16 | 2 | 30 | 0 | 3 | 51 |
| 可复现异常，成因待查 | 0 | 0 | 1 | 0 | 0 | 1 |
| 合计 | 28 | 4 | 81 | 5 | 14 | 132 |

先按会议定稿中的作者和单位对应关系筛选。至少一位作者把华为单位列为署名机构即纳入，包括合作论文。会务登记、作者过往任职、致谢、资助和机构关联本身不足以纳入。剔除的 28 篇中，26 篇仅有会务登记，另两篇依据研究中心或关联机构信息。无署名的记录在台账中不分级。

旧台账的 146 条候选中，144 篇有通读记录，其中 131 篇出过报告。另有 1 篇只核了部分内容就出了报告，1 篇仅核书目和机构。部分核查的第 1522 号在本轮因无署名剔除。本轮只复核旧报告所涉 132 篇，不能将 90/104 外推到所有华为署名论文、全部 ICLR 论文或 2026 年其他研究成果。未在旧报告中的 14 条候选也不能视为已经通过本轮复核。

## 判断依据

1. **一级，主要结论受影响。** 由原文、计算或反例足以判定至少一项核心结果必须改写。包括关键指标无法支持、主要排名反转、方法所依赖的理论保证失效或主比较必须限定条件。
2. **二级，局部实质问题。** 比较、计算、模型说明、证明或实验描述有确定错误，现有证据不足以推翻核心结果。例如只改变对照之间的名次，或修正增益幅度后主要胜负保持。
3. **三级，标注或引文错误。** 只需改正孤立的表号、标签、引文等，未发现实验分数或主要推论随之变化。
4. **四级，证据不足。** 有另一种与论文相容的合理解释，或需要原始日志、未舍入数、运行设置才能判断。这类记录不收录在本库。

对每项旧理由查会议原文、表注、定义、附录及可获得的代码或基准说明。按适用情况复算分母、量纲、舍入界限和汇总权重，区分同配置与不同运行，检查图文对应，或构造符合原假设的反例。定级按一篇中证据充分且影响最重的一项。边界说明中列出的待解现象不另计错。旧理由被撤回时，论文可能凭其他独立证据保留。

- [118 · MOSS](reports/118.md) 的表格均值允许其他权重。一级依据是定理 2 和自动缩放范围的反例。两步检验使用精确分数。100 步检验以十进制高精度递推和 PyTorch 双精度 AdamW 对照。两种 ε 和两档权重衰减均越界。这没有复现或否定论文的整套训练。
- [272 · HIS](reports/272.md) 对五项节点数与一项深度取平均，不能给出六个电路的平均节点数降幅。五个可算电路的平均降幅不能当作六个电路的改正值。
- [484 · TAPPA](reports/484.md) 两档排名变化基于 16 项等权均分。对其中一档，三个所印均分还违反了任何共同非负权重都须保持的关系。没有原始日志，无法确定是分项还是均值需要改动。
- [358 · Reasoning Scaffolding](reports/358.md) 的影响有条件。以论文另列的预测信号结果对比同规模基线，两项胜负反转。参考信号与主表数字相同不能证明作者用了哪种输入，更不能证明测试泄漏。若只计无须切换比较条件的前三例，则为 3 篇。
- [97 · Pusa](reports/97.md) 撤回了原报告对总体趋势的质疑。重新按 VBench-I2V 的公开代码核算 78 行，发现同一组分项在两处与所列 I2V 分数冲突，按一篇二级问题保留。

论文里的矛盾只证明相应陈述不能同时成立。未对每项模型训练和评测做端到端复现，也无法仅凭这些材料判定错误成因、作者分工、个人责任或机构责任。本次未作造假或学术不端认定。

[运行说明和复算范围](VERIFY.md) · [返回仓库首页](../README.md)
