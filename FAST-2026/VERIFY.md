# 复核方法 / Verification

[中文目录](README.md) · [English index](index.en.md)

用 Python 3 从本目录运行下列命令。只依赖标准库，无需联网。先把脚本中的数据与报告摘图及原件对照。复算只核对所列值及推导，不重做论文实验。

Run the following command here with Python 3 and the standard library. No network connection is needed. Compare the script inputs with the excerpts and original pages. These checks verify calculations and derivations without repeating experiments.

```
python verify.py
```

[清单](cases.json) 的 clips 依次记录原件页码（从 1 开始）与摘图边界，坐标单位为 PDF 点。四个坐标依次为左、上、右、下，两个坐标只列上、下，默认左右为 41 和 570。原点在左上角。

In the [manifest](cases.json), each clip gives the one-based page number and bounds in PDF points from the top left. Four coordinates specify left, top, right and bottom. Two specify top and bottom with left and right set to 41 and 570.

如需从原始位图复核 CacheSlide 图 10，可另装 PyMuPDF，再从本目录运行以下命令。脚本只读取 PDF 内嵌的 RGB 图像，不运行模型。

To check Figure 10 in CacheSlide directly, optionally install PyMuPDF and run the following from this directory. It reads the embedded RGB image without running any model.

```sh
python checks/CacheSlide.py papers/CacheSlide.pdf --pixels
```
