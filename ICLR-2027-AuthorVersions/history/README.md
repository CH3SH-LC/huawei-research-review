# ICLR 2027 相关署名稿的修订记录

[会议索引](../../2027.md) · [逐项发现](../findings.zh.md) · [表格](versions.csv) · [复核脚本](verify_versions.py) · [English](index.en.md)

按 arXiv 编号追溯有问题报告的 11 份多版本稿件。19 条早期记录中有 17 份华为署名 PDF，下表只比较报告所涉及的具体内容。另两条记录分别缺少正文和华为署名。

每个版本看自己的署名、样本、表注和公式。作者对某一版的会议说明不自动覆盖旧稿。这些版本只作对照，不增加论文或发现组的统计数。

RoboHarness 的旧版平均值低于任一分项，后续已修订。详见[第 7 页的单独复核](RoboHarness.md)。

在本目录运行 `python verify_versions.py`。脚本用 PyMuPDF 核对归档版本、引文、数字和指定字体。它不判断改动原因，也不复跑模型。

| 论文与早期原件 | 早期页码 | 对照稿报告 | 核对结果与限制 |
|---|---|---|---|
| [2606.19939v1](papers/2606.19939v1.pdf) · DiffMath | [10](papers/2606.19939v1.pdf#page=10) / [11](papers/2606.19939v1.pdf#page=11) / [21](papers/2606.19939v1.pdf#page=21) | [2606.19939v3](../../ICLR-2027-AuthorVersions/reports/R260619939.md) | **证据有变化**　第 10 页只说测试集超过 7,000 式，不能沿用 v3 的分母。第 21 页表 6 列有词元示例。 |
| [2606.19939v2](papers/2606.19939v2.pdf) · DiffMath | [4](papers/2606.19939v2.pdf#page=4) / [7](papers/2606.19939v2.pdf#page=7) / [8](papers/2606.19939v2.pdf#page=8) / [9](papers/2606.19939v2.pdf#page=9) | [2606.19939v3](../../ICLR-2027-AuthorVersions/reports/R260619939.md) | **证据有变化**　第 4 页把图 3 里的词元示例指向表 3，表 3 是消融实验。测试集仍只写超过 7,000 式。 |
| [2605.29893v1](papers/2605.29893v1.pdf) · RedundancyBench | [4](papers/2605.29893v1.pdf#page=4) | [2605.29893v2](../../ICLR-2027-AuthorVersions/reports/R260529893.md) | **统计对象不同**　初版写筛选后保留 200 条成功轨迹。v2 的 1,920 条轨迹及第一阶段均值不能套用于此版。 |
| [2610.05066v1](papers/2610.05066v1.pdf) · Salvation Lies Within | [1](papers/2610.05066v1.pdf#page=1) / [3](papers/2610.05066v1.pdf#page=3) / [13](papers/2610.05066v1.pdf#page=13) / [9](papers/2610.05066v1.pdf#page=9) / [27](papers/2610.05066v1.pdf#page=27) | [2610.05066v4](../../ICLR-2027-AuthorVersions/reports/R261005066.md) | **同项可核**　两条引文仍指向 GDiffRetro 和 JuDi。图 5、图 13 的八个子图写 RGG，表中写 RCG。 |
| [2610.05066v2](papers/2610.05066v2.pdf) · Salvation Lies Within | [1](papers/2610.05066v2.pdf#page=1) / [3](papers/2610.05066v2.pdf#page=3) / [13](papers/2610.05066v2.pdf#page=13) / [9](papers/2610.05066v2.pdf#page=9) / [27](papers/2610.05066v2.pdf#page=27) | [2610.05066v4](../../ICLR-2027-AuthorVersions/reports/R261005066.md) | **同项可核**　两条引文仍指向 GDiffRetro 和 JuDi。图 5、图 13 的八个子图写 RGG，表中写 RCG。 |
| [2610.05066v3](https://arxiv.org/abs/2610.05066v3) · Salvation Lies Within | — | [2610.05066v4](../../ICLR-2027-AuthorVersions/reports/R261005066.md) | **无正文**　arXiv 将该版标为撤下，备注说上传版本有误。无正文可比较。v4 另有公开全文。 |
| [2602.12876v1](papers/2602.12876v1.pdf) · BrowseComp-V³ | [5](papers/2602.12876v1.pdf#page=5) / [6](papers/2602.12876v1.pdf#page=6) | [2602.12876v2](../../arXiv-2026/reports/R260212876.md) | **同项可核**　第 6 页抽取文字与 v2 相同。按 300 题逐题计分，68.03%、39.13%、22.90%、11.41% 仍无整数解。 |
| [2607.18060v1](papers/2607.18060v1.pdf) · RoboHarness | [7](papers/2607.18060v1.pdf#page=7) | [2607.18060v3](../../arXiv-2026/reports/R260718060.md) | **旧版另有问题，后续已改**　π₀ 行的 53.6% 低于七个分项中的最小值 61.0%。v3 改了分项及总值，69.4% 可由官方权重复算。v3 的另两项差异见主报告。 |
| [2607.18060v2](papers/2607.18060v2.pdf) · RoboHarness | [7](papers/2607.18060v2.pdf#page=7) | [2607.18060v3](../../arXiv-2026/reports/R260718060.md) | **旧版另有问题，后续已改**　π₀ 行的 53.6% 低于七个分项中的最小值 61.0%。v3 改了分项及总值，69.4% 可由官方权重复算。v3 的另两项差异见主报告。 |
| [2607.19223v1](papers/2607.19223v1.pdf) · AdaFlash | [7](papers/2607.19223v1.pdf#page=7) | [2607.19223v3](../../arXiv-2026/reports/R260719223.md) | **同项可核**　并发 32 的 GSM8K 列，AdaFlash 的 1.59 倍仍比 OSD 的 1.60 倍字重更高。v1 用 Medium 和 Regular，v2 用 Bold 和 Roman。 |
| [2607.19223v2](papers/2607.19223v2.pdf) · AdaFlash | [7](papers/2607.19223v2.pdf#page=7) | [2607.19223v3](../../arXiv-2026/reports/R260719223.md) | **同项可核**　并发 32 的 GSM8K 列，AdaFlash 的 1.59 倍仍比 OSD 的 1.60 倍字重更高。v1 用 Medium 和 Regular，v2 用 Bold 和 Roman。 |
| [2609.34971v1](papers/2609.34971v1.pdf) · Action-Space Shaping | [29](papers/2609.34971v1.pdf#page=29) | [2609.34971v2](../../arXiv-2026/reports/R260934971.md) | **证据有变化**　表 13 的 0.08 与紧随的 0.09 仍不一致。未在 v1 找到 v2 中关于 0.10 上限的同一句话。 |
| [2609.39494v1](papers/2609.39494v1.pdf) · Disentangling Self-Distillation | [5](papers/2609.39494v1.pdf#page=5) / [8](papers/2609.39494v1.pdf#page=8) | [2609.39494v2](../../arXiv-2026/reports/R260939494.md) | **同项可核**　第 5 页列五档、20 种配置和 1,200 次训练，第 8 页的图又有第六档 0.5。仅比较设置和刻度。 |
| [2611.07976v1](papers/2611.07976v1.pdf) · QRAE | [7](papers/2611.07976v1.pdf#page=7) / [16](papers/2611.07976v1.pdf#page=16) / [20](papers/2611.07976v1.pdf#page=20) | [2611.07976v2](../../arXiv-2026/reports/R261107976.md) | **同项可核**　相同的单次运行说明、题数与基线列。保留一位小数，830 题有两格不可行，824 题有三格不可行。 |
| [2610.24791v1](papers/2610.24791v1.pdf) · UniAVC | [9](papers/2610.24791v1.pdf#page=9) / [17](papers/2610.24791v1.pdf#page=17) | [2610.24791v3](../../arXiv-2026/reports/R261024791.md) | **证据有变化**　第 9 页把 AQ 归为跨模态，第 17 页定义为 UTMOSv2 音频分。未找到 v3 第 18 页明确归为单模态的那句文字。 |
| [2610.24791v2](papers/2610.24791v2.pdf) · UniAVC | [9](papers/2610.24791v2.pdf#page=9) / [17](papers/2610.24791v2.pdf#page=17) | [2610.24791v3](../../arXiv-2026/reports/R261024791.md) | **证据有变化**　第 9 页把 AQ 归为跨模态，第 17 页定义为 UTMOSv2 音频分。未找到 v3 第 18 页明确归为单模态的那句文字。 |
| [2511.00602v1](papers/2511.00602v1.pdf) · OpenSIR | [4](papers/2511.00602v1.pdf#page=4) / [7](papers/2511.00602v1.pdf#page=7) / [8](papers/2511.00602v1.pdf#page=8) / [15](papers/2511.00602v1.pdf#page=15) / [22](papers/2511.00602v1.pdf#page=22) | [2511.00602v4](../../arXiv-2025/reports/R251100602.md) | **证据有变化**　三项有效率、图 8 的招聘条件和题目标签问题均可定位。第 7 页为表 2，未见 v4 表 6 所列的同一行成绩。 |
| [2511.00602v2](papers/2511.00602v2.pdf) · OpenSIR | [4](papers/2511.00602v2.pdf#page=4) / [8](papers/2511.00602v2.pdf#page=8) / [16](papers/2511.00602v2.pdf#page=16) / [27](papers/2511.00602v2.pdf#page=27) | [2511.00602v4](../../arXiv-2025/reports/R251100602.md) | **证据有变化**　三项有效率、图 8 的招聘条件和题目标签问题仍在。未见 v4 表 6 的同一行成绩。 |
| [2511.00602v3](https://arxiv.org/abs/2511.00602v3) · OpenSIR | 1 | [2511.00602v4](../../arXiv-2025/reports/R251100602.md) | **无华为署名**　首页列爱丁堡大学、帝国理工学院和 Miniml.AI，未列华为。只用作署名变化的记录，不归入华为成果。 |
