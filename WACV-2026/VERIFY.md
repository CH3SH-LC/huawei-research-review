# 复核说明 · Verification notes

[中文索引](README.md) · [English index](index.en.md) · [离线阅读 / Reader](index.html)

## 怎样核对

每份报告可独立阅读。打开报告中的 PDF 链接，按随附文件页序查看原文。W013 的图 6 要按图下方标签从左往右计列。W014 的两点例子用于区分正文和公式。W016 的 3D 组不包括未测的去雪项，4D 组包括该项。W017 的最后两列是 PLCC、SRCC，缺测符号不参加排名。

本次只收首页明确列出华为且能由具体原文定位的问题。一级影响主要结论，二级影响局部比较或方法说明，三级限于标注或引文。按每篇证据最强的主要问题归类。未列入并不代表其余论文没有问题。

随附 PDF 取自 [GenAI4ELab 的固定版本](https://huggingface.co/datasets/GenAI4ELab/papercli-papers-wacv/tree/7c069f5bb190a525ae6e686f15834759ca50340a/pdfs/wacv/2026)，与先前存档的 SHA-256 一致。[来源表](sources.csv) 列出 CVF 原址、镜像、DOI 和 IEEE 向 Crossref 提交的题录链接。metadata 目录保存这些题录中的 DOI、题名、作者及其单位、出版方、论文集名和日期。未能从官网取得独立副本做逐字节比较。

## Reading the evidence

Page numbers count from the beginning of each enclosed PDF. In W013 count the labels below Figure 6 from the left. W014 uses a two-point illustration to distinguish the rules. For W016 exclude desnowing on 3D and include it on 4D. For W017 use PLCC followed by SRCC in the last two columns and skip missing scores.

A paper must explicitly list a Huawei affiliation on its title page. Tier 1 affects a main conclusion, Tier 2 a local comparison or method description, and Tier 3 a label or citation. Each paper is counted once. Absence from this collection does not certify a paper as error-free.

The PDFs came from the [pinned GenAI4ELab mirror](https://huggingface.co/datasets/GenAI4ELab/papercli-papers-wacv/tree/7c069f5bb190a525ae6e686f15834759ca50340a/pdfs/wacv/2026). Their SHA-256 hashes match earlier archived copies. The [source register](sources.csv) gives CVF, mirror, DOI and Crossref links. The metadata directory contains selected fields from IEEE deposits, including the author affiliations. An independent byte comparison against the publisher or CVF was unavailable.

## 离线检查 / Offline checks

在本目录用 Python 3.10 或更新版本运行。前两条只用标准库。第三条单独复算一篇。最后一条为可选项，需 PyMuPDF。  
Run from this directory with Python 3.10 or later. Only the optional final command needs PyMuPDF.

```sh
python verify.py
python recalculate.py
python recalculate.py W014
python verify.py --images
```

[verify.py](verify.py) 比对[文件指纹](SHA256SUMS.txt)、本地链接、题录和摘图清单。[清单](manifest.json) 中 rect 为 PDF 页左上角起算的点坐标，顺序为左、上、右、下。可选的像素检查按 2.5 倍重新渲染，渲染库版本不同可能导致差异。[复算程序](recalculate.py) 使用手工逐项抄录的表值，不运行模型。

The integrity check covers hashes, local destinations, metadata and excerpt entries. The manifest records rectangles in points from the upper left, ordered left, top, right, bottom. The optional pixel check renders at 2.5×. Renderer versions can affect pixel equality. The calculation script uses manually transcribed table cells and runs no models.
