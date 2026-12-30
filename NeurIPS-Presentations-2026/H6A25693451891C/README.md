# 第 6 页把深度估计表标为相机位姿估计

**TurboVGGT: Fast Visual Geometry Reconstruction with Adaptive Alternating Attention**  
NeurIPS 2026 报告幻灯片 · H6A25693451891C · 第3级

[下载原件](original.pdf) · [会方来源](https://neurips.cc/media/neurips-2026/Slides/151960.pdf) · [check.py](check.py)

第 1 页 David Huang、Guile Wu、Chengjie Huang、Dongfeng Bai 标 1，对应华为诺亚方舟实验室。Bingbing Liu 标 3，对应华为基础模型部门。

## 逐项核对

报告共 8 页。第 6 页右上表和左下表都写相机位姿估计。右上表的第三个数据集为 Sintel，左下表为 RealEstate10K。

右上表按 AbsRel 和 δ<1.25 列出结果。TurboVGGT 在 7-Scenes、N-RGBD、Sintel 的指标对依次为 (0.296, 0.980)、(0.013, 0.994)、(0.287, 0.650)。

同题作者稿 2605.14315v2 第 8 页表 3 明确标为深度估计，三个数据集、指标和上述六个数逐一相同。第 6 页左下的位姿表则使用 RRA、RTA 和 AUC。

依右上表题引用会把深度结果当成位姿结果。仅确认这份报告的表题错误。作者稿用作对照，不把问题归到论文。

## 原件局部

**报告第 1 页署名** · 页码与矩形坐标，单位为点 (1, 18, 157, 947, 351)

![报告第 1 页署名](view-1.png)

**报告第 6 页右上表** · 页码与矩形坐标，单位为点 (6, 570, 77, 949, 220)

![报告第 6 页右上表](view-2.png)

**报告第 6 页左下表** · 页码与矩形坐标，单位为点 (6, 5, 366, 591, 502)

![报告第 6 页左下表](view-3.png)

**作者稿第 8 页表 3** · 页码与矩形坐标，单位为点 (8, 123, 187, 490, 280)

![作者稿第 8 页表 3](view-4.png)

## 复核方法

[对照原件](reference.pdf) · [arXiv 2605.14315v2](https://arxiv.org/pdf/2605.14315v2)  
SHA-256 `15abf1a47b6075bc817062fa4000c5f8489a90267f1bde471c77aaae9501403b`

脚本用 PyMuPDF 核对两个原件的指纹、幻灯片表题和作者稿表 3 文本。幻灯片中的表格是位图，需对照局部图逐格目视核验。

```sh
python check.py
```

下载原件 SHA-256 `0271ca37954c21e158398fc96a0a0543b799df15e80703ecccc422b8d83a6611`
