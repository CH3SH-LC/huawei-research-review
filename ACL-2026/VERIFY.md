# 核验方法 / Verification

[中文目录](README.md) · [English index](index.en.md) · [来源表 / Sources](sources.csv)

## 如何复核

1. 本目录以本次研究清单登记的 ACL Anthology 论文为范围。主会、Findings、产业轨和系统演示按出版卷归类。同名讲座、海报或预印本不另计。逐篇对照 PDF 首页的作者和单位，报告只列一位可定位的署名例子。单位与作者之间以原文上标或署名排版为准。
2. 通过报告链接打开 originals 中的全文，按 PDF 自第一页起算的页序查找表、图、式或段落。若阅读器忽略页码链接，请直接跳页。文件按 sources.csv 中的 SHA-256 固定，archive_timestamp 是所用存档的抓取时间。后续修订或其他载体需另核。
3. 核对分母、方向、单位、权重和舍入。使用同一批样本、同一分母或一次二元计分等条件的结论，只在报告写明的范围内成立。脚本以列出的数值和可复算反例为输入，不能替代对照原文。纯图文差异由读者按报告定位目视核验。仅列能定位的具体问题，证据不足或有合理解释且无其他确定问题的条目不列入。
4. 在本目录运行 `python verify.py`，使用 Python 3.10 或以上的标准库核验文件、索引、页码链接并串行运行复算脚本。加 `--verbose` 显示逐项输出。加 `--pdf` 需安装 PyMuPDF，检查页数和首页文字。命令不联网，不运行论文提供的训练或推理程序。外部仓库按各报告固定的提交另核，不代表论文实验使用同一提交。

## How to check

1. The scope is the registered ACL Anthology papers for this review. Proceedings identifiers separate the main conference, Findings, industry and demos. Talks, posters and preprints do not add duplicate entries. Each report gives one example of a Huawei affiliation verified against the author block on the first page.
2. Open the complete PDF in originals. Page links count from the first PDF page. Jump manually if a reader ignores the fragment. The SHA-256 and archive timestamp in sources.csv identify the snapshot checked. Later revisions and other versions require separate comparison.
3. Check denominators, direction, units, weighting and rounding against the indicated figure, equation or table. Conditional results apply only under the stated assumptions. Scripts reproduce arithmetic from the reported inputs or demonstrate counterexamples. They cannot replace comparison with the source. Visual discrepancies require direct inspection. Cases with insufficient evidence or a reasonable reconciliation and no other confirmed issue are omitted.
4. Run `python verify.py` in this directory with Python 3.10 or newer. Standard-library checks cover the manifest, indexes, page links and sequential recalculations. Add `--verbose` for outputs or `--pdf` with PyMuPDF installed for page counts and first-page text. Checks are offline. They do not run any training or inference software. Repository observations refer to the linked revisions only.


## 补查与版本 / Additional screening and version checks

本会主会原登记 35 篇。按本会 23 个录播题名对照 ACL Anthology 出版卷，补查主会 2 篇、Findings 0 篇，已计入目录的核对总量。只按录播署名、不见论文首页作者单位的，不归入华为署名。此次未对本会全部论文逐篇筛查单位。

The original roster had 35 main papers. Matching 23 recorded talk titles against ACL Anthology volumes added 2 main and 0 Findings papers to the review counts. A talk affiliation alone did not qualify a paper. This was not a conference-wide affiliation census.

逐份 PDF 按出版标识与官方 XML 对照 CRC32。来源表同时列出出版页码、XML 链接及初始登记或补查标记。网页后续变化以包内原件为准。

PDF CRC32 values were checked by publication ID against the official volume XML. The source table lists the published page range, XML link and roster or supplemental status. The archived PDF defines the version reviewed.

另可将报告 67 所列训练文件的本地路径传给 `python checks/67.py`（需 pyarrow），并将报告 596 所列仓库 ZIP 路径传给 `python checks/596.py`（标准库）。这些步骤在默认的离线核验之外。

For the optional source comparisons, pass the pinned training file path to `python checks/67.py` with pyarrow installed and the repository ZIP path to `python checks/596.py` using the standard library. See the corresponding reports for the exact versions.
