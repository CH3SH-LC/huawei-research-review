# ICLR 2027 · 华为署名公开稿核查

[English](index.en.md)　·　[首页](../README.md)　·　[数据](confirmed.csv)　·　[原文和来源](sources.csv)　·　[离线核验](VERIFY.md)

只列作者在稿件、题录或个人及项目网站上明确提及 ICLR 2027、且有可核实问题的署名稿。作者署名以所附 PDF 为准。没有根据匿名投稿的题名给作者或机构归属。

已核 49 份署名稿，共 1,343 页。47 份核对了正文和附录，2 份只核了部分内容。29 份有确证问题，20 份在所查范围内未见确证问题，后者只列在覆盖清单中。

[全部已核版本与范围](reviewed.csv)

| 作者说明 | 已核 | 正文和附录 | 部分内容 | 确证问题 | 未见确证问题 |
|---|---:|---:|---:|---:|---:|
| 自述录用或会议论文 | 42 | 40 | 2 | 24 | 18 |
| 仅自述投稿或在审 | 7 | 7 | 0 | 5 | 2 |

[逐项明细 · 29 份报告，43 组发现，含 2 组需额外假设的复算](findings.zh.md) · [CSV](findings.csv) · [早期版本对照](history/README.md)

[离线复核全部报告](verify_findings.py)　在仓库根目录运行 `python ICLR-2027-AuthorVersions/verify_findings.py --images`。省略 `--images` 可跳过截图重绘。脚本核对索引与文件，复跑各报告的计算。文字释义需对照原页判断。

未进行模型重训和大规模评测。无法复算时，报告注明计算口径以及可能改变判断的其他解释。

[逐条来源](venue-evidence.csv)　·　[仅看有直接记录的稿件](direct-sources.csv)　·　[版本核对](editions.csv)

按来源筛选，有 47 份可查到直接记录，其中 40 份标为录用或会议论文，7 份只标投稿或在审，合计 28 份有确证问题。另有 2 份仅见作者公告摘要，其中 1 份有确证问题。选择直接记录只改变会议归类的取证范围，不改变论文问题本身。

2026-12-29 核对 arXiv 题录，49 份的当时最新版本号与存档一致。题录核对只比较版本号，不能确认会议定稿。

作者对投稿或录用的说明与正式会议决定分开。这里的篇数不代表录用数，也不能用来计算整个会议或机构的问题率。

每篇按影响最大的确证问题计一次。核查未判断作者动机，也不能据此认定学术不端。

本页共链接 29 份报告。11 份由稿件或题录标明会议，另有 18 份以作者公告为据。后一组与预印本目录共用报告。

下表已包含页面末尾由作者公告确认会议关联的稿件。

| 版本说明 | I | II | III | 合计 |
|---|---:|---:|---:|---:|
| 作者标为录用或会议论文 | 0 | 19 | 5 | 24 |
| 作者仅标为投稿或在审 | 0 | 4 | 1 | 5 |
| 全部 | 0 | 23 | 6 | 29 |

I · 主要结论须修正或补充条件

II · 局部实质问题

III · 标注、引文或排印问题

## 作者标为录用或会议论文

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| II | [DiffMath: Symbol- and Graph-Aware Latent Diffusion Transformer for Handwritten Mathematical Expression Generation](reports/R260619939.md)<br>2606.19939v3 | 按全测试集逐式计一次，表 2 有三项命中率无法复算 | [PDF](papers/R260619939.pdf) · [核验](checks/R260619939.py) |
| II | [The Non-Player Character Bank](reports/R261228679.md)<br>2612.28679v1 | 表 32 的状态跟随案例数比图 3 分项合计少 34 | [PDF](papers/R261228679.pdf) · [核验](checks/R261228679.py) |
| II | [Flexible Reveal-Orders for Reinforcement Learning of Masked Diffusion Language Models](reports/R261235007.md)<br>2612.35007v1 | 图 3 有三个点低于基线，表 5 的对应增益却为正 | [PDF](papers/R261235007.pdf) · [核验](checks/R261235007.py) |
| II | [SIEVE: Estimate-Aware Clustering in the Query-Induced Space for Sparse Attention](reports/R261240324.md)<br>2612.40324v1 | 算法 1 在查询矩阵正定时仍可能把零向量除以零 | [PDF](papers/R261240324.pdf) · [核验](checks/R261240324.py) |
| III | [AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration](reports/R261237562.md)<br>2612.37562v1 | 表 17 的词错率说明指向了未列词错率的表 1 | [PDF](papers/R261237562.pdf) · [核验](checks/R261237562.py) |
| III | [InkFlow: Beyond Style Transfer via Writing Flow Learning for Online Handwriting Generation](reports/R261239032.md)<br>2612.39032v1 | 图 5 的数据集缩写少了末尾的 B | [PDF](papers/R261239032.pdf) · [核验](checks/R261239032.py) |

## 作者仅标为投稿或在审

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| II | [Redundant or Necessary? A Benchmark for Detecting Redundant Steps in Agent Trajectories](reports/R260529893.md)<br>2605.29893v2 | 第一阶段的平均冗余步数与最终样本数不一致 | [PDF](papers/R260529893.pdf) · [核验](checks/R260529893.py) |
| II | [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](reports/R260935257.md)<br>2609.35257v1 | 表 29 的 12 项结果中，8 项对应五个随机种子，附录 H.2 写的是三个 | [PDF](papers/R260935257.pdf) · [核验](checks/R260935257.py) |
| II | [The Domain Is a Residue: Adapting Self-Supervised Features, Not Generators](reports/R260937330.md)<br>2609.37330v1 | 检测得分 0.153 不能说明仅保留了约六分之一的物体 | [PDF](papers/R260937330.pdf) · [核验](checks/R260937330.py) |
| II | [Probability-Signature Dynamics: Unpacking Modular Addition Learning Within Two-Layer Networks](reports/R261011833.md)<br>2610.11833v1 | 命题 2 的条件允许多个频率同时发散，证明却断言一个频率占据全部能量 | [PDF](papers/R261011833.pdf) · [核验](checks/R261011833.py) |
| III | [Salvation Lies Within: Eliciting Inherent Style Transfer in Step-Distilled Diffusion Models](reports/R261005066.md)<br>2610.05066v4 | 两处背景引文分别指向逆合成预测和语言模型解码论文 | [PDF](papers/R261005066.pdf) · [核验](checks/R261005066.py) |

## 作者公告及论文目录补充的记录

以下原稿的存档时间可能早于公告。核查结果仅适用于所附署名稿。同一篇在预印本目录中不另计一次。

| 层级 | 署名稿与报告 | 问题 | 证据 |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](../arXiv-2026/reports/R260210999.md)<br>2602.10999v1 | 表 9 的 29 个仓库合计 1,616 个任务，比表题少 39 个 | [作者说明](https://github.com/LiberCoders/CLI-Gym/blob/77e94db8abc45ee5cb1bc6eb5240eadca7065699/README.md#L28)<br>作者公告 · [PDF](../arXiv-2026/papers/R260210999.pdf) · [核验](../arXiv-2026/checks/R260210999.py) |
| II | [BrowseComp-$V^3$: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents](../arXiv-2026/reports/R260212876.md)<br>2602.12876v2 | 表 2 的四个平均成功率无法按图 2 的题数复算 | [作者说明](https://jiepengzhou.github.io/)<br>Jiepeng Zhou 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260212876.pdf) · [核验](../arXiv-2026/checks/R260212876.py) |
| II | [OmniaBench: Benchmarking General AI Agents Across Diverse Scenarios](../arXiv-2026/reports/R260714989.md)<br>2607.14989v1 | 两张数据集统计表中的工具数和实体数无法按任务数复得 | [作者说明](https://gao-hongcheng.github.io/)<br>Hongcheng Gao 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260714989.pdf) · [核验](../arXiv-2026/checks/R260714989.py) |
| II | [RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](../arXiv-2026/reports/R260718060.md)<br>2607.18060v3 | 表 1 中两条基线的总分不符合表注的统一加权规则 | [作者说明](https://github.com/markli1hoshipu/markli1hoshipu/blob/2c9108d71ca40f640c05bc9048552998c381fdd5/README.md)<br>Zhiyuan Li 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260718060.pdf) · [核验](../arXiv-2026/checks/R260718060.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](../arXiv-2026/reports/R260719223.md)<br>2607.19223v3 | 表 1 的 GSM8K 列把 1.59 倍加粗为最佳，另一个方法为 1.60 倍 | [作者说明](https://www.lamda.nju.edu.cn/qianyy/)<br>Yu-Yang Qian 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260719223.pdf) · [核验](../arXiv-2026/checks/R260719223.py) |
| II | [EviSplat: Preserving Multi-View Evidence in 3D Gaussian Splatting for Open-Vocabulary Segmentation](../arXiv-2026/reports/R260934853.md)<br>2609.34853v1 | 图 C.3 的存储量与排除共享存储的计量规则不相容 | [作者说明](https://seung-hun-lee.github.io/)<br>Seunghun Lee 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260934853.pdf) · [核验](../arXiv-2026/checks/R260934853.py) |
| II | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](../arXiv-2026/reports/R260934971.md)<br>2609.34971v2 | 正文称单工具表示变体与原始得分相差不超过 0.10，表 8 中有两处相差 0.23 | [作者说明](https://cartus.github.io/publications/)<br>Zhijiang Guo 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260934971.pdf) · [核验](../arXiv-2026/checks/R260934971.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](../arXiv-2026/reports/R260937889.md)<br>2609.37889v1 | 表 8 默认行的六项成绩不能得到所列均值 70.67 | [作者说明](https://www.lamda.nju.edu.cn/zhoudw/publication.html)<br>Da-Wei Zhou 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260937889.pdf) · [核验](../arXiv-2026/checks/R260937889.py) |
| II | [Disentangling Self-Distillation: Measuring and Modeling Acquisition and Retention](../arXiv-2026/reports/R260939494.md)<br>2609.39494v2 | 表 3a 的五档更新率没有涵盖图 2a 结论所用的最高档 | [作者说明](https://fr.linkedin.com/in/luiszuin/fr)<br>Luis Henrique Zuin 的公告摘要，短链指向该文，未指定版本，未取得独立帖子链接 · [PDF](../arXiv-2026/papers/R260939494.pdf) · [核验](../arXiv-2026/checks/R260939494.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](../arXiv-2026/reports/R261006011.md)<br>2610.06011v1 | 表 5 的接受长度在六项和五项上提高，正文分别少数一项 | [作者说明](https://tonyckc.github.io/)<br>Kecheng Chen 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R261006011.pdf) · [核验](../arXiv-2026/checks/R261006011.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](../arXiv-2026/reports/R261020538.md)<br>2610.20538v1 | 三项基线分数在主表与附录中不同，HTML 最低错误率也被同时归给两个模型 | [作者说明](https://qiushisun.github.io/)<br>Qiushi Sun 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R261020538.pdf) · [核验](../arXiv-2026/checks/R261020538.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](../arXiv-2026/reports/R261107976.md)<br>2611.07976v2 | 表 1 五项基线成功率无法按公开题数和单次判分口径舍入得到 | [作者说明](https://wangyaqing.github.io/publications/)<br>Yaqing Wang 的论文目录，题名与全部作者相符，未指定预印本版本 · [PDF](../arXiv-2026/papers/R261107976.pdf) · [核验](../arXiv-2026/checks/R261107976.py) |
| II | [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](../arXiv-2026/reports/R261200862.md)<br>2612.00862v1 | 表 9 的高优先级记录占 30.8%，正文写作 32.4% | [作者说明](https://elvin-yiming-du.github.io/)<br>作者个人主页，2026 年 12 月 22 日 · [PDF](../arXiv-2026/papers/R261200862.pdf) · [核验](../arXiv-2026/checks/R261200862.py) |
| II | [From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](../arXiv-2026/reports/R261216865.md)<br>2612.16865v1 | 表 26 两行配对数采用不同的计数单位 | [作者说明](https://github.com/fdabench/FDABench2/blob/c1f867503c7ed7d97129d2ea46a06a33848bd4f0/README.md#L22)<br>作者公告 · [PDF](../arXiv-2026/papers/R261216865.pdf) · [核验](../arXiv-2026/checks/R261216865.py) |
| III | [Spatial Grafting: Grounding 3D Features for Flow-Matching Robot Policies](../arXiv-2026/reports/R260935249.md)<br>2609.35249v1 | 表 VIII 缺少正文承诺的 Spatial Forcing 逐任务成绩 | [作者说明](https://github.com/markli1hoshipu/markli1hoshipu/blob/2c9108d71ca40f640c05bc9048552998c381fdd5/README.md)<br>Zhiyuan Li 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R260935249.pdf) · [核验](../arXiv-2026/checks/R260935249.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](../arXiv-2026/reports/R261024791.md)<br>2610.24791v3 | 两处消融分析对音频质量指标 AQ 的分类不一致 | [作者说明](https://github.com/HKUST-LongGroup/uniavc-model/blob/85cad75e449a3d1fd5837ce3a7a4d9d9b993ddc4/README.md#L22)<br>作者公告 · [PDF](../arXiv-2026/papers/R261024791.pdf) · [核验](../arXiv-2026/checks/R261024791.py) |
| III | [ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents](../arXiv-2026/reports/R261203336.md)<br>2612.03336v1 | SWE-rebench 与 SWE-smith 的论文集年份均为 2025，参考文献写成了 2026 | [作者说明](https://chaofantao.top/)<br>Chaofan Tao 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2026/papers/R261203336.pdf) · [核验](../arXiv-2026/checks/R261203336.py) |
| II | [OpenSIR: Open-Ended Self-Improving Reasoner](../arXiv-2025/reports/R251100602.md)<br>2511.00602v4 | 表 3 的三项有效率与文中每组 300 题的计数口径不相容 | [作者说明](https://kwanwaichung.github.io/)<br>Wai-Chung Kwan 的论文目录，同条目列出预印本链接 · [PDF](../arXiv-2025/papers/R251100602.pdf) · [核验](../arXiv-2025/checks/R251100602.py) |
