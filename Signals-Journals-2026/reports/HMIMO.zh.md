[返回目录](../README.md) · [English](HMIMO.en.md) · 二级

# 定理 2 的二值阵列增益在一个允许角度下超出总功率预算约 16.4%

**Holographic MIMO Multi-Cell Communications**

Kangda Zhi, Tianyu Yang, Shuangyang Li, Yi Song, Tuo Wu, Songyan Xue, Fangzhou Wu, Giuseppe Caire

[IEEE TWC 25 (2026)](https://doi.org/10.1109/twc.2026.3724073) · [完整原件](../papers/HMIMO.pdf) · [原件来源](https://depositonce.tu-berlin.de/bitstreams/133d2bd2-dfeb-43f2-ba60-ee5401bef0d9/download) · [Python](../checks/HMIMO.py)

## 署名与出处

首页列 Tianyu Yang、Songyan Xue 和 Fangzhou Wu 所属单位为华为技术杜塞尔多夫公司。采用柏林工业大学存档的 IEEE 排版版。

## 原文定位

PDF 第 10 页式（62）、（64）及定理 2 式（68）、（72），第 11 页图 2 的参数。式（64）要求发射功率 ‖Qtw‖² 不超过 p。二值设计使用固定增益 w=√(2p/M)。

## 核算

取 M=40，按图 2 令 f=28 GHz、Δ=c/(8f)、α=0.6、β=29.56f/10⁹。用 c≈3×10⁸ m/s，令 ψ=2π/5，按定理 2 反解得到 sin φ≈0.1886，即 φ≈10.87°。以 n=m−1 计数，余弦为正的 n 模 5 余数为 0、1、4。因此 40 个单元有 24 个接通。把式（62）的衰减也算入，实际功率与预算之比为 (2/40) 乘以所有接通位置的 exp(−2αΔn) 之和，约为 1.1638。

## 影响与边界

定理中的信噪比本就用了近似。这里检验的是式（64）的功率上限。即使保留准确衰减，给定增益也不能对所有角度都满足该约束。可按实际接通单元归一化或限制适用角度。本例没有复现图 2 的抽样角度，也不能据此否定多小区实验。

## 原页摘图

[p. 1](../papers/HMIMO.pdf#page=1)

![p. 1](../evidence/HMIMO-1-p1.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-2-p10.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-3-p10.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-4-p10.png)

[p. 11](../papers/HMIMO.pdf#page=11)

![p. 11](../evidence/HMIMO-5-p11.png)

SHA-256 · `1d3201a95df67f6b737b2eb838292f1c5f7cf790e45c60e45b4c0879d5099b49`
