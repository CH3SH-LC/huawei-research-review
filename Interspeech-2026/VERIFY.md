# Interspeech 2026 · 原文和复算 / Verification

[中文索引](README.md) · [English index](index.en.md) · [离线阅读 / Reader](index.html)

## 核对顺序

从索引打开单篇报告。先看问题对应的表格、图或公式，再读前后文，检查基线、指标方向和分组是否一致。页码按随附 PDF 从 1 起算。首页署名图给出作者与机构的对应关系。

原件来自 ISCA Archive。[来源表](sources.csv) 列出官方题录、原件地址、DOI 和文件指纹。metadata 文件摘录官网题录页的 citation 元数据，页面提供的字段因会场而异。署名判断以论文原件为准。

一级影响主要结论，二级影响局部比较或方法说明，三级限于标注、排印或引文。每篇只按所列问题中的最高层级计一次。未收录不表示没有问题。

## How to check a finding

Open the individual report from either index. Compare each excerpt with the surrounding text in the enclosed PDF, checking the baseline, direction of the metric and grouping. Count pages from 1. The title-page image shows how authors are linked to institutions.

The PDFs come from ISCA Archive. The [source register](sources.csv) gives official records, PDF links, DOIs and file hashes. Each metadata file contains selected citation fields from the official landing page. Fields vary by venue. Affiliation decisions rely on the paper itself.

Tier 1 affects a main conclusion, Tier 2 a local comparison or method description, and Tier 3 a label, typographical detail or citation. Each paper counts once at the highest applicable tier. Absence from this list does not certify a paper as error-free.

## 离线核验 / Offline checks

在本目录使用 Python 3.10 或更新版本。最后一条可选，需 PyMuPDF，其余只用标准库。  
Run from this folder with Python 3.10 or later. Only the optional final command needs PyMuPDF.

```sh
python verify.py
python recalculate.py
python recalculate.py S002
python verify.py --images
```

[verify.py](verify.py) 比对 [SHA-256](SHA256SUMS.txt)、本地链接和[摘图清单](manifest.json)。每个 rect 依次为左、上、右、下坐标，单位为点，原点在页面左上角。像素核对按 2.5 倍重新渲染，结果可能受库版本影响。[复算程序](recalculate.py) 采用人工核对的表值。文字标签需直接对照原图。未执行模型。

The integrity check covers hashes, local destinations and manifest entries. Each rectangle gives left, top, right and bottom in points from the upper left. The optional pixel check renders at 2.5×. Renderer versions can affect pixel equality. The arithmetic uses manually checked values. Compare text labels directly with the excerpts. No models were run.
