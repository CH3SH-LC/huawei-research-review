# 复核方法 / Verification

[中文目录](README.md) · [English index](index.en.md)

用 Python 3 从本目录运行下列命令。只依赖标准库，无需联网。各脚本使用代码中手工抄录的表值和系数，请先与报告中的摘图及原件相应页核对。复算不涉及模型或硬件测试。

Run the following command here using Python 3 with the standard library and no network connection. Compare the constants in each script against the page excerpts and full PDF. The scripts check arithmetic on transcribed values. They do not evaluate models or hardware.

```
python verify.py
```

[材料清单](cases.json) 的 clips 记录 PDF 页码（从 1 开始）、上边界、下边界，坐标单位为 PDF 点，原点在左上。每篇报告列有独立脚本和作者存档。署名以论文首页为准。卷内四篇的期刊论坛编号与作者存档首页相符。期刊目录可能采用不同的登记月份。

In the [manifest](cases.json), clips lists the one-based page, top and bottom in PDF points from the top left. The first page of each author copy identifies the affiliation and the same forum ID as the journal listing. The listing month can differ from the month in the PDF header. Each report links its own check and author copy.
