[返回目录](../README.md) · [English](MOISST.en.md) · 二级

# PandaSet 上两张表的完整方法数值不同，三项比较的领先方随之改变

**Refining Ground Truth Poses in Autonomous Driving Datasets via Neural Rendering**

Quentin Herau, Nathan Piasco, Moussab Bennehar, Luis Roldao, Dzmitry Tsishkou, Bingbing Liu, Cyrille Migniot, Pascal Vasseur, Cedric Demonceaux

[IEEE RA-L 11(11), 2026 · HAL accepted preprint](https://doi.org/10.1109/lra.2026.3732898) · [完整原件](../papers/MOISST.pdf) · [原件来源](https://u-picardie.hal.science/hal-05749195/document) · [Python](../checks/MOISST.py)

[Crossref](https://api.crossref.org/works/10.1109/lra.2026.3732898)

## 署名与出处

HAL 封面后的第 2 页列 Quentin Herau、Nathan Piasco、Moussab Bennehar、Luis Roldão、Dzmitry Tsishkou 和 Bingbing Liu 所属单位为华为诺亚方舟实验室。核查的是标有 PREPRINT VERSION 的录用稿。

## 原文定位

PDF 第 5 页列出 PandaSet 的十段数据，第 6 页称 MOISST++ 在新视图合成指标上全面领先。第 7 页表 III(b) 和第 8 页表 IV 都注明 NeRF-LS。表 IV(b) 指定第三行为默认完整配置。

## 核算

依 PSNR、SSIM、LPIPS 的次序，表 III(b) 的原始位姿为 22.08、0.788、0.482，与表 IV(a) 一致。SOAC++ 为 22.32、0.800、0.441。主表的 MOISST++ 为 22.36、0.803、0.433，前两项越高越好，末项越低越好，因此三项都领先。表 IV(b) 的默认完整配置为 22.15、0.796、0.471，三项都落后于同一组 SOAC++ 对照。即使用末行独立外参版本的 22.25、0.799、0.465，仍然如此。

## 影响与边界

两张表列出的完整方法都优于原始位姿。差异影响对 SOAC++ 的领先结论。如果主表与消融另行训练或使用了其他随机种子，数值可能变化。这里不把跨表代换当作新实验，也不能判定哪组值应被替换。

## 原页摘图

[p. 2](../papers/MOISST.pdf#page=2)

![p. 2](../evidence/MOISST-1-p2.png)

[p. 5](../papers/MOISST.pdf#page=5)

![p. 5](../evidence/MOISST-2-p5.png)

[p. 6](../papers/MOISST.pdf#page=6)

![p. 6](../evidence/MOISST-3-p6.png)

[p. 7](../papers/MOISST.pdf#page=7)

![p. 7](../evidence/MOISST-4-p7.png)

[p. 8](../papers/MOISST.pdf#page=8)

![p. 8](../evidence/MOISST-5-p8.png)

SHA-256 · `d018847cc42b760c7e59c3301802c76f2cf15db50f5de40e67b629651b2551c4`
