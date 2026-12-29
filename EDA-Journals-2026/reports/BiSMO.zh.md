[返回目录](../README.md) · [English](BiSMO.en.md) · 二级

# BiSMO-RL 的两项误差下降约 31% 和 33%，低于正文的 45.6% 和 50.1%

**Efficient Bilevel Source Mask Optimization**

Guojin Chen, Peng Xu, Hongquan He, Hao Geng, Bei Yu

[IEEE TCAD 45(9), September 2026](https://doi.org/10.1109/tcad.2025.3650385) · [完整原件](../papers/BiSMO.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~byu/papers/J184-TCAD2026-SMO.pdf) · [Python](../checks/BiSMO.py)

## 署名与出处

首页列 Guojin Chen 所属单位为华为（香港）。采用香港中文大学存档的 IEEE 期刊版。

## 原文定位

PDF 第 8 页（4131 页）右栏第 2 项与第 9 页表 III(b)、(c)。文中比较对象为最佳 AM-SMO。Abbe-Abbe [6] 在三个数据集的 L2 和 PVB 均优于另一种 AM-SMO。

## 核算

以 [6] 为基线，表中 L2 均值从 37861 降至 25970，降幅为 11891/37861 ≈ 31.4%。PVB 从 55635 降至 37126，降幅为 18509/55635 ≈ 33.3%。即使先逐数据集算降幅再等权平均，也得不到 45.6% 和 50.1%。反过来，以 RL 为分母计算 [6] 比 RL 高多少，得到约 45.8% 和 49.9%，接近原文数字。

## 影响与边界

三组结果都支持 RL 降低误差。问题在于正文把相对最佳对照的降幅写大了。反向计算只提示一种可能的解释，无法确定作者实际采用的算法。

## 原页摘图

[p. 1](../papers/BiSMO.pdf#page=1)

![p. 1](../evidence/BiSMO-1-p1.png)

[p. 8](../papers/BiSMO.pdf#page=8)

![p. 8](../evidence/BiSMO-2-p8.png)

[p. 9](../papers/BiSMO.pdf#page=9)

![p. 9](../evidence/BiSMO-3-p9.png)

SHA-256 · `713e2e9ec1a915054d702defb8681e558e7ae59fc794f0bf1ebb2cda4fe943c3`
