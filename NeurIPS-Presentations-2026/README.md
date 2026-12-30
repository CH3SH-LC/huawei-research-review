# NeurIPS 2026 会议海报与报告幻灯片

[首页](../README.md) · [English](index.en.md) · [下载清单](presentations.csv) · [离线核验](verify.py)

会方存档的四张海报和一份幻灯片均有华为署名。三份材料的统计或比较结果存在局部问题，另两份有表题或引文编号错误。此处只列有确证问题的材料。海报、幻灯片与论文分开核查，不把这五项计入会议论文篇数，也不据此判断作者意图。

| 会议材料 | 级别 | 发现与逐份报告 | 原件和验证 |
|---|---|---|---|
| PEARL: Solver-in-the-Loop Interactive Optimization Modeling from Natural Language | II | [两行 SIRL 宏平均偏低，32B 对比的领先幅度随之改变](H75A57A94DC4809/README.md) | [海报](H75A57A94DC4809/original.png) · [会方](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152032.png) · [代码](H75A57A94DC4809/check.py) |
| S²MoE: Shared-Subspace Mixture of Sparse Experts for Model Merging | II | [表 2 的 Weight Avg 行无法按共同列权重得到 0.391](H6F5E2C9F786469/README.md) | [海报](H6F5E2C9F786469/original.png) · [会方](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152479.png) · [代码](H6F5E2C9F786469/check.py) |
| WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis | II | [WorldCoder-Core 环图的 15 项占比合计为 92.3%](H163182DEEFBAF9/README.md) | [海报](H163182DEEFBAF9/original.png) · [会方](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/139687.png) · [代码](H163182DEEFBAF9/check.py) |
| G²TR: Generation-Guided Visual Token Reduction for Separate-Encoder Unified Multimodal Models | III | [海报两处对同五种方法的引文编号逐一相差 1](H00B5A5BD38E728/README.md) | [海报](H00B5A5BD38E728/original.png) · [会方](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/155624.png) · [代码](H00B5A5BD38E728/check.py) |
| TurboVGGT: Fast Visual Geometry Reconstruction with Adaptive Alternating Attention | III | [第 6 页把深度估计表标为相机位姿估计](H6A25693451891C/README.md) | [幻灯片](H6A25693451891C/original.pdf) · [会方](https://neurips.cc/media/neurips-2026/Slides/151960.pdf) · [代码](H6A25693451891C/check.py) |

## 如何核对

在本目录用 Python 3.10 或更高版本运行 `python -B verify.py`，需安装 Pillow 和 PyMuPDF。脚本先校验文件哈希，再依次检查原件和报告中的计算。海报脚本还逐像素核对截图。海报上的数据由人工抄录，请对照各篇所附原图核对抄录值。幻灯片报告同时附有用作比对的[作者稿](H6A25693451891C/reference.pdf)。

二级指局部实质问题，三级指文字、引文或标注错误。各篇报告均注明影响范围。脚本只处理存档文件，不调用模型。
