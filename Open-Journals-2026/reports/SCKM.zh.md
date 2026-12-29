[返回目录](../README.md) · [English](SCKM.en.md) · 二级

# 式 (16) 未归一化，式 (17) 与之不等价，表 3 的排名方向也与正文相反

**SCKM: Symmetric Co-Skew Moment for User Selection in Federated Learning**

Liangyan Li, Yangyi Liu, Yimo Ning, Stefano Rini, Jun Chen

[Entropy 28(6), 630 (2026)](https://doi.org/10.3390/e28060630) · [完整原件](../papers/SCKM.pdf) · [原件来源](https://pmc-oa-opendata.s3.amazonaws.com/PMC13298477.1/PMC13298477.1.pdf) · [Python](../checks/SCKM.py)

[PMC13298477](https://pmc.ncbi.nlm.nih.gov/articles/PMC13298477/)

## 署名与出处

第 1 页 Liangyan Li 的单位 1 为 Huawei Technologies Co., Ltd., Waterloo。原件为 PubMed Central 开放档案所存 Entropy 期刊版，页码按 PDF 计。

## 原文定位

第 17 页第 9 节给出尺度 σ₁、σ₂ 和耦合参数 ρ 的范围，将式 (16) 称为联合密度，将式 (17) 称为展开式。第 18 页指出 ρ=0 时应还原为独立边缘分布的乘积。另见第 6 页第 4 节、第 7 页表 3 和第 8 页式 (6) 下方。

## 核算

**总质量。** 取 σ₁=σ₂=1、ρ=0，式 (16) 化为 C exp(−|g₁|³−|g₂|³)，其中 C=4Γ(2/3)/(3^(2/3)π)。在正半轴令 u=x³，利用偶对称得到 exp(−|x|³) 在实线上的积分为 2Γ(1/3)/3。于是二维积分为 C[2Γ(1/3)/3]²≈2.6438，超过 1。即便不代入常数，ρ=0 时两个尺度均从 1 改成 2，会让积分变成原来的 4 倍，前因子并没有随之改变。

**展开。** 保持单位尺度和 ρ=0，代入 (−1,0)。式 (16) 的指数为 −1，式 (17) 用了带符号的立方，指数变成 +1。即使只取正坐标 (1,1)，在 ρ=1/2 时，式 (16) 指数前的正量是 2×1.5³=6.75，式 (17) 则是 2×(1+0.5³)+3×0.5×2=5.25。改一个归一化常数不能消除这种差别。

**排名。** 第 6 页说排名越低越好，式 (6) 下方也说第 1 名最优。表 3 标题写越高越好。All 的 Avg 行中，按数值最小选中的是平方距离 d₂²（1.72），最大则是 cos₁（8.05）。SCKM 列为 7.03。这里比较的是表 3 的排名，第 8 页另定义的相对准确率才明确取大为佳。

## 影响与边界

第 9 节用这一分布解释三阶矩的作用，作者也明确限定了理论讨论的范围。两个公式不能按原样支持这一概率解释。排名方向冲突会改变读者对表 3 的解读。这些问题没有直接否定客户端选择方法的实测表现。

## 原页摘图

[p. 1](../papers/SCKM.pdf#page=1)

![p. 1](../evidence/SCKM-1-p1.png)

[p. 6](../papers/SCKM.pdf#page=6)

![p. 6](../evidence/SCKM-2-p6.png)

[p. 7](../papers/SCKM.pdf#page=7)

![p. 7](../evidence/SCKM-3-p7.png)

[p. 8](../papers/SCKM.pdf#page=8)

![p. 8](../evidence/SCKM-4-p8.png)

[p. 17](../papers/SCKM.pdf#page=17)

![p. 17](../evidence/SCKM-5-p17.png)

[p. 18](../papers/SCKM.pdf#page=18)

![p. 18](../evidence/SCKM-6-p18.png)

SHA-256 · `572bfb41393b1915aa6f544b71e7cd7a7a79129fda80b5521f9946157fe660c8`
