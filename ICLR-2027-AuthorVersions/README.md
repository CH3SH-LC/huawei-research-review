# ICLR 2027 · 华为署名公开稿核查

[English](index.en.md)　·　[首页](../README.md)　·　[数据](confirmed.csv)　·　[原文和来源](sources.csv)　·　[离线核验](VERIFY.md)

只列作者在稿件、该版本题录或公开公告中明确提及 ICLR 2027、且有可核实问题的署名稿。作者署名以所附 PDF 为准。没有根据匿名投稿的题名给作者或机构归属。

作者对投稿或录用的说明与正式会议决定分开。这里的篇数不代表录用数，也不能用来计算整个会议或机构的问题率。

每篇按影响最大的确证问题计一次。核查未判断作者动机，也不能据此认定学术不端。

本页共链接 12 份报告。9 份由稿件或题录标明会议，另有 3 份以作者公告为据。后一组与预印本目录共用报告。

下表已包含页面末尾由作者公告确认会议关联的稿件。

| 版本说明 | I | II | III | 合计 |
|---|---:|---:|---:|---:|
| 作者标为录用或会议论文 | 0 | 4 | 4 | 8 |
| 作者仅标为投稿或在审 | 0 | 3 | 1 | 4 |
| 全部 | 0 | 7 | 5 | 12 |

I · 主要结论须修正或补充条件

II · 局部实质问题

III · 标注、引文或排印问题

## 作者标为录用或会议论文

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| II | [The Non-Player Character Bank](reports/R261228679.md)<br>2612.28679v1 | 表 32 的状态跟随案例数比图 3 分项合计少 34 | [PDF](papers/R261228679.pdf) · [核验](checks/R261228679.py) |
| II | [Flexible Reveal-Orders for Reinforcement Learning of Masked Diffusion Language Models](reports/R261235007.md)<br>2612.35007v1 | 图 3 有三个点低于基线，表 5 的对应增益却为正 | [PDF](papers/R261235007.pdf) · [核验](checks/R261235007.py) |
| III | [DiffMath: Symbol- and Graph-Aware Latent Diffusion Transformer for Handwritten Mathematical Expression Generation](reports/R260619939.md)<br>2606.19939v3 | 词元示例被写成表 3，实际位于图 3 | [PDF](papers/R260619939.pdf) · [核验](checks/R260619939.py) |
| III | [AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration](reports/R261237562.md)<br>2612.37562v1 | 表 17 的词错率说明指向了未列词错率的表 1 | [PDF](papers/R261237562.pdf) · [核验](checks/R261237562.py) |
| III | [InkFlow: Beyond Style Transfer via Writing Flow Learning for Online Handwriting Generation](reports/R261239032.md)<br>2612.39032v1 | 图 5 的数据集缩写少了末尾的 B | [PDF](papers/R261239032.pdf) · [核验](checks/R261239032.py) |

## 作者仅标为投稿或在审

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| II | [Redundant or Necessary? A Benchmark for Detecting Redundant Steps in Agent Trajectories](reports/R260529893.md)<br>2605.29893v2 | 第一阶段的平均冗余步数与最终样本数不一致 | [PDF](papers/R260529893.pdf) · [核验](checks/R260529893.py) |
| II | [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](reports/R260935257.md)<br>2609.35257v1 | 表 29 的 RTE 结果可由五个种子复算，正文却写三个 | [PDF](papers/R260935257.pdf) · [核验](checks/R260935257.py) |
| II | [Probability-Signature Dynamics: Unpacking Modular Addition Learning Within Two-Layer Networks](reports/R261011833.md)<br>2610.11833v1 | 命题 2 的条件允许多个频率同时发散，证明却断言一个频率占据全部能量 | [PDF](papers/R261011833.pdf) · [核验](checks/R261011833.py) |
| III | [Salvation Lies Within: Eliciting Inherent Style Transfer in Step-Distilled Diffusion Models](reports/R261005066.md)<br>2610.05066v4 | 两处背景引文分别指向逆合成预测和语言模型解码论文 | [PDF](papers/R261005066.pdf) · [核验](checks/R261005066.py) |

## 作者公告补充的录用自述

以下原稿的存档时间可能早于公告。核查结果仅适用于所附署名稿。同一篇在预印本目录中不另计一次。

| 层级 | 署名稿与报告 | 问题 | 证据 |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](../arXiv-2026/reports/R260210999.md)<br>2602.10999v1 | 表 9 的 29 个仓库合计 1,616 个任务，比表题少 39 个 | [录用自述](https://github.com/LiberCoders/CLI-Gym/blob/77e94db8abc45ee5cb1bc6eb5240eadca7065699/README.md#L28) · [PDF](../arXiv-2026/papers/R260210999.pdf) · [核验](../arXiv-2026/checks/R260210999.py) |
| II | [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](../arXiv-2026/reports/R261200862.md)<br>2612.00862v1 | 表 9 的高优先级记录占 30.8%，正文写作 32.4% | [录用自述](https://elvin-yiming-du.github.io/) · [PDF](../arXiv-2026/papers/R261200862.pdf) · [核验](../arXiv-2026/checks/R261200862.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](../arXiv-2026/reports/R261024791.md)<br>2610.24791v3 | 两处消融分析对音频质量指标 AQ 的分类不一致 | [录用自述](https://github.com/HKUST-LongGroup/uniavc-model/blob/85cad75e449a3d1fd5837ce3a7a4d9d9b993ddc4/README.md#L22) · [PDF](../arXiv-2026/papers/R261024791.pdf) · [核验](../arXiv-2026/checks/R261024791.py) |
