# AISTATS 2026 · 核验说明 / Verification

[中文索引](README.md) · [English index](index.en.md) · [本次输出 / Recorded output](verification.txt) · [离线页](index.html)

从本目录执行。可用单个编号缩小核验范围。 / Run in this directory. Optionally select an ID.

```sh
python -m pip install -r requirements.txt
python verify.py
python verify.py salem26a
```

[verify.py](verify.py) 先检查 [SHA256SUMS.txt](SHA256SUMS.txt) 全部条目，再按 [manifest.json](manifest.json) 核对选定 PDF 的 SHA-256、实际页数、首页署名对应和证据页文字。页码按 PDF 从 1 开始计，与出版社卷页范围分列。PyMuPDF 提取文字后按 NFKD 分解，仅保留字母和数字并转为小写，再以 UTF-8 编码求 SHA-256。此步骤不能判断上下标、正负号、公式顺序或表格列关系，须打开对应页面逐项核实。

[checks.py](checks.py) 仅验算报告所列算式。假设、证明、定义和图文关系应人工对读。未执行论文源码、训练或评测模型。

如需核对作者源码，可联网执行 `python compare.py`。程序按 [upstream.csv](upstream.csv) 读取固定版本并比对文件指纹，不导入或执行下载内容。

[verify.py](verify.py) checks every file in [SHA256SUMS.txt](SHA256SUMS.txt). For the selected PDFs it checks SHA-256, physical length, byline markers and text on the cited pages against [manifest.json](manifest.json). Links count from the first PDF page. Publisher pagination is listed separately. Text extracted with PyMuPDF is normalized to NFKD, restricted to letters and numbers, lowercased and hashed as UTF-8. Inspect the pages for signs, indices, formula order and column alignment.

[checks.py](checks.py) verifies the reported calculations. Read the assumptions, proofs, definitions and figures alongside the sources. No paper code or model was run.

To check author source files online, run `python compare.py`. It compares pinned versions in [upstream.csv](upstream.csv) by digest without importing or executing downloads.
