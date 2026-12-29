# 离线核验 / Offline verification

[中文](README.md) · [English](index.en.md)

使用 Python 3.10 以上和 PyMuPDF。在此目录运行 `python verify.py`，核对 SHA256SUMS.txt 中的文件并逐项执行脚本。也可单独运行 checks 中任意脚本。默认读取 papers 内完整原件，另给路径时按报告的版本顺序传入全部文件。不要启用 -O。

先对照报告中的原页图片与 PDF。页码从 1 起算。公式的单位和符号需直接对照图像，文本定位不能取代这一步。evidence 中的 agenda.json 保存 IEEE 议程链接、摘录、网页哈希和原件信息。可手动访问 IEEE 索引复核。网站可能变更，脚本不会联网。只核公开汇报中明确写出的关系，未重做实验。

Use Python 3.10+ with PyMuPDF. Run `python verify.py` here to verify the SHA256SUMS.txt entries and execute each check. Individual scripts under checks read the full PDFs in papers by default. For overrides, supply all file paths in report order. Keep assertions enabled.

Compare the images to the PDFs first. Page numbers start at 1. Check formula symbols and units visually, since text anchors alone cannot verify the notation. Each agenda.json contains IEEE links, index extracts, page hashes and PDF metadata. The index can be checked manually online. Websites may change. The scripts run offline. No experiments were repeated.
