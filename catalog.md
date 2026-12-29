# 按原件查报告 / Find a review by PDF

[ICLR 2027 逐篇核查 / Reviews](2027.md) · [覆盖范围 / Coverage](ICLR-2027-AuthorVersions/reviewed.csv) · [跨年总表 / Catalogue](catalog.csv) · [首页 / Home](README.md)

ICLR 2027 目前查到 49 份有华为署名、作者明确说明会议关系的稿件，其中 29 份有可定位的问题。投稿和录用自述在表中分列。会议正式版本仍需单独核对。

For ICLR 2027, 49 public manuscripts list a Huawei affiliation and specify the conference connection. We documented issues in 29. The table distinguishes author reports of submission and acceptance. The proceedings version requires a separate check.

## 怎么查 / Using the catalogue

[总表](catalog.csv)把 ICLR 2027 放在最前面。可按题名、编号或 SHA-256 查找原文、双语报告、复算方法和来源。每个文件只占一行，合计 847 个核查对象。相同研究的不同版本可能各占一行。工作组材料单列。此表不能用来推算问题率或认定学术不端。

[Search](catalog.csv) by title, ID or SHA-256 for the PDF, report in both languages, checks and sources. ICLR 2027 appears first. The 847 entries count distinct files selected for review with a documented finding. Different versions of one work can occupy several rows. Working group records are marked separately. This table cannot establish a prevalence rate or misconduct.

## 同一文件的补充核查 / Additional checks on the same files

两个索引收录的原文件逐字节相同。下表保留分别发现的问题和原始核查路径。 / Each pair shares one PDF. Both sets of checks remain available.

| 稿件 / File | 合并入口 / Review | 另次核验 / Further evidence |
|---|---|---|
| [R260410436](arXiv-2026/papers/R260410436.pdf) | [TrafficSignEval 四类图像合计 119 张，无法覆盖所述 195 张](arXiv-2026/reports/R260410436.md)<br>TrafficSignEval lists 119 images across four categories against a stated total of 195 | [SignReasoner 的结构化评测有一个反例，两项消融增益也对调了](CVPRF-2026/reports/F010.md)<br>SignReasoner has an exception to the protocol comparison and two reversed gains |
| [R260411144](arXiv-2026/papers/R260411144.pdf) | [20 个数据集的分项成绩与四个报告均值不相容](arXiv-2026/reports/R260411144.md)<br>Four reported means disagree with the results for 20 datasets | [KEC 搭配 TAC 的三项均值与 20 个数据集的明细不符](CVPRF-2026/reports/F003.md)<br>Three KEC with TAC averages disagree with the 20 dataset rows |
| [R260717473](arXiv-2026/papers/R260717473.pdf) | [图 3a 选用的两种主干都不是表 4 中表现最好的 PP 配置](arXiv-2026/reports/R260717473.md)<br>Neither backbone chosen for Figure 3a is the best PP configuration in Table 4 | [表 2 标为 PNN 的 PP 数值与表 4 的 FCN 行一致](ICTIR-2026/reports/S10.md)<br>The PP values labeled PNN in Table 2 match the FCN row of Table 4 |

## 文件范围 / Which files are counted

| 类别 / Scope | 原件 / Files |
|---|---:|
| 企业期刊 / Corporate publication | 2 |
| 作者稿 / Author manuscript | 255 |
| 出版记录 / Publication index | 531 |
| 单列版本 / Separate versions | 52 |
| 工作组文件 / Working group record | 4 |
| 技术报告 / Technical presentation | 3 |

在同版重合时，总表以合并了交叉核验的作者稿为入口。2026 年会议、期刊及其他版本的原有分组保留各自口径。 / For overlaps, the catalogue uses the author manuscript review with links to the other checks. Venue and version indexes retain their own scope.

各组 papers 和 originals 目录共 858 条 PDF 路径，按文件内容去重为 855 份。下列 8 份不另计一项，包括同组修订、证明出处和对猜想的讨论。猜想遇到反例不等于论文有误。

The papers and originals directories contain 858 paths and 855 distinct PDFs. The 8 items below are retained as revisions, proof sources or discussions. A counterexample to a conjecture alone does not count as a paper error.

| 用途 / Use | 存档 / Archive | 来源 / Source |
|---|---|---|
| 同组修订 / Revision | [AgendaMay_02c.pdf](IEEE8023-WorkingGroup-2026/papers/AgendaMay_02c.pdf) | [原始记录 / Record](https://www.ieee802.org/3/dj/public/26_05/brown_3dj_02c_2605.pdf) |
| 同组修订 / Revision | [AgendaMay_02d.pdf](IEEE8023-WorkingGroup-2026/papers/AgendaMay_02d.pdf) | [原始记录 / Record](https://www.ieee802.org/3/dj/public/26_05/brown_3dj_02d_2605.pdf) |
| 同组修订 / Revision | [AgendaMay_02e.pdf](IEEE8023-WorkingGroup-2026/papers/AgendaMay_02e.pdf) | [原始记录 / Record](https://www.ieee802.org/3/dj/public/26_05/brown_3dj_02e_2605.pdf) |
| 同组修订 / Revision | [AgendaJuly_02c.pdf](IEEE8023-WorkingGroup-2026/papers/AgendaJuly_02c.pdf) | [原始记录 / Record](https://www.ieee802.org/3/dj/public/26_07/brown_3dj_02c_2607.pdf) |
| 同组修订 / Revision | [AgendaSeptember_02c.pdf](IEEE8023-WorkingGroup-2026/papers/AgendaSeptember_02c.pdf) | [原始记录 / Record](https://www.ieee802.org/3/dj/public/26_09/brown_3dj_02c_2609.pdf) |
| 猜想讨论 / Conjecture discussion | [370.pdf](ICML-2026/papers/370.pdf) | [原始记录 / Record](https://proceedings.mlr.press/v306/popov26a.html) |
| 猜想讨论 / Conjecture discussion | [371.pdf](ICML-2026/papers/371.pdf) | [原始记录 / Record](https://proceedings.mlr.press/v306/yaakoubi26a.html) |
| 证明出处 / Proof source | [F013-proof.pdf](CVPRF-2026/papers/F013-proof.pdf) | [原始记录 / Record](https://arxiv.org/pdf/2506.17697v3) |

下载完整仓库后，在根目录运行 `python verify_catalog.py`。脚本会复核各原件的 SHA-256、报告路径和版本合并关系。每篇的具体复算方法见总表的核验列。

Run `python verify_catalog.py` from the repository root after downloading the full archive. It checks the PDF digests, local report paths and duplicate grouping. The Verification column links to the individual checks.
