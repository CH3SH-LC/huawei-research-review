# 核验方法 / Verification

[中文目录](README.md) · [English index](index.en.md) · [来源表 / Sources](sources.csv)

## 核验范围和步骤

1. 从下列正式出版卷的 XML 排查题名和作者单位，并与研究清单交叉核对。检索词包括 Huawei、华为、Noah’s Ark、HiSilicon、HW-TSC 和 Futurewei。作者资料可能缺漏或反映其他时期的任职情况。逐篇核对候选论文首页，只收作者单位与华为明确对应且存在可复核问题的版本。首页署名例子不代表该作者对所述问题负有个人责任。
2. 点击报告中的页码，按 PDF 第一页为第 1 页计数。若阅读器不响应跳页链接，可手动跳到该页。出版卷按论文编号核对 PDF 的 CRC32。来源表的 SHA-256 固定所核文件，archive_timestamp 记录该版本的存档时间。修订版另核。
3. 核对样本口径、单位、方向、权重和舍入。用脚本复算时须逐项对照 PDF 的输入值。条件性判断仅在报告写明的条件下成立。有合理解释且无其他确定问题的论文不列出。目录中的数量不能用来推算全会问题比例，作者元数据缺失的论文也可能漏检。
4. 在本目录运行 `python verify.py`，Python 3.10 以上标准库即可校验文件、页面链接并依次复算。加 `--verbose` 查看输出。加 `--pdf` 需安装 PyMuPDF，可查页数及首页文字。脚本离线运行，图文差异须参照原件目视核对。外部材料按各报告的来源链接另行比对。

## Scope and procedure

1. We screened titles and affiliations in the published volumes below and cross-checked the review roster. Terms included Huawei, 华为, Noah’s Ark, HiSilicon, HW-TSC and Futurewei. Metadata may be incomplete or reflect other employment dates. Each listed paper has both a confirmed Huawei author affiliation in its first-page author block and a verifiable issue. Naming one affiliated author identifies the paper and assigns no personal responsibility.
2. Page numbers count from the first PDF page. Jump manually if a link opens the document at the beginning. The PDF CRC32 was compared with the corresponding paper ID in the volume XML. The source table gives the archived file’s SHA-256 and time of capture. Later revisions need separate review.
3. Check populations, units, direction, weights and rounding against the original. Verify script inputs against the cited pages. Conditional claims apply only under the stated assumptions. A plausible reconciliation with no remaining confirmed issue leads to exclusion. Incomplete metadata may leave papers undiscovered. These counts cannot establish prevalence across the venue.
4. Run `python verify.py` here with Python 3.10 or newer for offline file, link and arithmetic checks. Add `--verbose` for outputs or `--pdf` with PyMuPDF installed for page counts and first-page text. Compare figures visually and consult the linked sources for external evidence.


## 出版目录 / Proceedings

下列数字为所查 XML 各卷的条目数，排除编号 0。只有筛出的候选论文进入首页核对，目录统计的样本数另列。

The counts below describe XML entries excluding item 0. Only screened candidates underwent PDF review. The index gives the review counts separately.

- [2026.acl-demo](https://aclanthology.org/volumes/2026.acl-demo/) · 85
- [2026.acl-industry](https://aclanthology.org/volumes/2026.acl-industry/) · 154
- [2026.acl-long](https://aclanthology.org/volumes/2026.acl-long/) · 2222
- [2026.acl-short](https://aclanthology.org/volumes/2026.acl-short/) · 74
- [2026.acl-srw](https://aclanthology.org/volumes/2026.acl-srw/) · 109
- [2026.acl-tutorials](https://aclanthology.org/volumes/2026.acl-tutorials/) · 6
- [2026.findings-acl](https://aclanthology.org/volumes/2026.findings-acl/) · 2163

本包排除了首批已经核对的 75 篇，其中也包括当时未列问题的论文。

The 75 papers already checked in the first review, including those omitted from its public index, are excluded here.

本次以机构、题名和登记清单初筛，再利用 OpenReview、ORCID 作者标识及合作者线索补查。35 篇新增候选中有 7 篇的 PDF 明列华为作者单位，进入内容复核。仅作者标识相同不算署名证据。

After checking affiliations, titles and the roster, we used OpenReview and ORCID identifiers and coauthor leads to locate further candidates. Of the 35 additional papers screened, 7 explicitly listed a Huawei affiliation in the PDF and underwent substantive review. An author identifier alone did not establish an affiliation.
