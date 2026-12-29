# 核验方法 / Verification

[中文目录](README.md) · [English index](index.en.md) · [来源表 / Sources](sources.csv)

## 收录范围 / Published volumes

- [2026.tacl-1](https://aclanthology.org/volumes/2026.tacl-1/) · 131

## 核验步骤

1. 本次依据 2026 年 12 月 29 日查到的 ACL Anthology 正式目录，排除编号 0。逐份筛查 131 篇 PDF 前两页的可提取文字，检索 Huawei、华为、Noah’s Ark、HW-TSC、HiSilicon 和 Futurewei 及部分变体。核对命中处与首页作者单位，1 篇进入内容复核。关键词可能遗漏图像文字、拼写变体或其他页的署名。论文署名只用于划定范围，不能据此归属个人责任。
2. 按题名、作者、DOI 和页数核对卷目。97 份 PDF 的 CRC32 与卷目 XML 相符，其余 34 份文件与目录记录有字节差异，未用来认定论文问题。所列每篇原件的 CRC32 与卷目相符，来源表另给 SHA-256 和存档时间。结论只适用于对应版本。
3. 报告链接按 PDF 物理页码定位，封面计为第一页。核对原文中表头、脚注、方法定义和取值后，再逐项检查复算代码的输入。表间差异须结合报告列出的条件理解。未发现问题的论文不列入公开索引，数量不代表期刊的问题比例。
4. 本目录内用 Python 3.10 或更新版本运行 `python verify.py`。附加 `--verbose` 打印计算结果，附加 `--pdf` 时需要 PyMuPDF，可核对页数和首页文字。脚本离线校验文件和本地链接，语义判断和表格位置须回到原件确认。

## Procedure

1. We screened 131 PDFs in the ACL Anthology volumes available on 29 December 2026, excluding item 0. We searched the first two pages for Huawei, 华为, Noah’s Ark, HW-TSC, HiSilicon, Futurewei and variants. Checking hits against first-page author blocks left 1 papers for substantive review. Image-only text, unusual spellings and affiliations on later pages may escape detection. Affiliation identifies scope and assigns no individual responsibility.
2. We compared titles, authors, DOIs and page counts with the volume records. For 97 PDFs the CRC32 matched the XML. The other 34 files differed at the byte level and were excluded from findings. All listed PDFs match the volume CRC32. The source table records SHA-256 digests and capture times. Findings apply only to those versions.
3. Page links count from the first PDF page. Compare headings, notes, method definitions and entries with the script inputs. Read discrepancies under the stated conditions. Omission from this index implies no assurance about a paper. Counts do not estimate the prevalence of errors in the journal.
4. Run `python verify.py` in this directory with Python 3.10 or later. Add `--verbose` for calculations or `--pdf` with PyMuPDF for page counts and first-page text. The checks run offline. Confirm the meaning and placement of table entries against the original.
