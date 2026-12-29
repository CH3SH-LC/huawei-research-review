# 核验方法 / Verification

使用 Python 3.11 或以上版本及 PyMuPDF，在本目录运行 `python -B verify.py`。脚本逐项校验 [SHA-256](SHA256SUMS.txt) 和本地链接，再比对摘页与整期 PDF 的页面尺寸、文本与内容流，复算年报同比并核对图 5 的标注、位置与柱高。脚本不访问网络。原件链接、页号、指纹及取图范围见 [cases.json](cases.json)。提取文章保留完整跨页，摘页文件具有独立哈希。取图框按整期 PDF 页码从 1 计数，坐标为 PyMuPDF 点。年报第 64 页和期刊版权页另作对照。

The offline command `python -B verify.py` requires Python 3.11+ and PyMuPDF. It checks listed hashes, local links, page dimensions, extracted text and content streams, then compares annual growth and measures the bars against their labels. Article extracts preserve the entire spreads and have their own hashes. Clip coordinates in [cases.json](cases.json) refer to 1-based physical issue pages and PyMuPDF points.

如已保存整份[华为 2025 年度报告](https://www-file.huawei.com/dam/asset/view/3022d6c92652427fa0d7f72dcc72daa2.pdf)，还可将文件路径作为参数传给第一篇脚本，核验整份年报指纹和第 64 页摘录。  
With the [full annual report](https://www-file.huawei.com/dam/asset/view/3022d6c92652427fa0d7f72dcc72daa2.pdf) saved locally, optionally check its hash and compare page 64 with the included extract.

```
python -B checks/HT101-05.py path/to/annual-report-2025.pdf
```

[中文](README.md) · [English](index.en.md)
