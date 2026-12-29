# ICLR 2026 · 华为署名论文逐篇复核（补查）

[English index](index.en.md)　·　[仓库首页](../README.md)　·　[核验说明](VERIFY.md)　·　[双语数据](confirmed.csv)　·　[来源和哈希](sources.csv)

本目录列出原先 132 份报告之外的新增核查。原批次保留的 90 篇见[原索引](../ICLR-2026/README.md)，两批无重合。

此批共收录 **5 篇**。每篇须在论文作者单位中明确列出华为，且能从所附证据核实至少一处具体问题。每篇按影响最大的已核实问题计一次。

核查只涉及文中具体陈述，不能据此认定动机或学术不端。筛查仍在进行，不能用收录篇数估算整个会议或机构的问题率。

| 层级 | 篇数 |
|---|---:|
| I · 主要结论须修正或补充条件 | 1 |
| II · 局部实质问题 | 3 |
| III · 标注、引文或排印问题 | 1 |

## I · 主要结论须修正或补充条件

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I050 | [Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning](reports/I050.md) | 定理 4.2 的证明漏掉散度项，两个上界也推不出两项互信息同时最大化 | [PDF](papers/I050.pdf) · [核验](checks/I050.py) |

## II · 局部实质问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I004 | [CASteer: Cross-Attention Steering for Controllable Concept Erasure](reports/I004.md) | 式 (2) 下方的归一化分母多了平方，式 (5) 因而不保证保长 | [PDF](papers/I004.pdf) · [核验](checks/I004.py) |
| I019 | [TyphoonMLA: A Mixed Naive-Absorb MLA Kernel For Shared Prefix](reports/I019.md) | 小批次吞吐量反例限定了“所有批次都领先”的说法 | [PDF](papers/I019.pdf) · [核验](checks/I019.py) |
| I049 | [Grounding-IQA: Grounding Multimodal Language Model for Image Quality Assessment](reports/I049.md) | 补充材料表 3 的 Manga109 最高分与同页文字不符 | [PDF](papers/I049.pdf) · [核验](checks/I049.py) |

## III · 标注、引文或排印问题

| 编号 | 论文与单篇报告 | 核实的问题 | 材料 |
|---|---|---|---|
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | 表 8 把较低的 F1 标成最佳 | [PDF](papers/I131.pdf) · [核验](checks/I131.py) |
