[返回目录](../README.md) · [English](Mirrors.en.md) · 二级

# 式（7）把两个横向分量都乘以同一偏导数，导致沿一条直线的场恒定

**On the Non-Paraxial Diffraction of the Set of All Possible Stigmatic Pairs of Mirrors**

Rafael G. González-Acuña

[Photonics 13(8), 741 (2026)](https://doi.org/10.3390/photonics13080741) · [完整原件](../papers/Mirrors.pdf) · [原件来源](https://www.mdpi.com/2304-6732/13/8/741/pdf) · [Python](../checks/Mirrors.py)

## 署名与出处

首页列 Rafael G. González-Acuña 所属单位为华为技术相机实验室。采用 Photonics 出版方原件。

## 原文定位

PDF 第 3 页式（7）最后一行，第 4 页对波前偏导数的定义，第 5 页示例和图 3 说明以及第 6 页关于焦斑宽度的讨论。

## 核算

记 X=r cos φ，Y=r sin φ。末行两个相位项分子分别含 X∂ᵧw 和 Y∂ᵧw，分母相同。因此横向相位只依赖 X+Y。固定轴向位置 z 后，观察点从 (0,0) 移到 (t,−t) 时，每个积分点的相位完全不变。式中其余因子不含观察点的 X、Y，于是整条直线上的场及强度与轴上一样。该结论对任意 t 成立，无需数值积分。

## 影响与边界

如果中心为亮峰，按此式沿这个方向就不会降到半高。它不能给出两个横向方向都局域的点扩散函数。图 3 中央是包含 z 轴的截面，单凭此图不能检验上述横向直线。这里指出的是所印公式的限制，不能由此判断实际计算时使用了什么相位。

## 原页摘图

[p. 1](../papers/Mirrors.pdf#page=1)

![p. 1](../evidence/Mirrors-1-p1.png)

[p. 3](../papers/Mirrors.pdf#page=3)

![p. 3](../evidence/Mirrors-2-p3.png)

[p. 4](../papers/Mirrors.pdf#page=4)

![p. 4](../evidence/Mirrors-3-p4.png)

[p. 5](../papers/Mirrors.pdf#page=5)

![p. 5](../evidence/Mirrors-4-p5.png)

[p. 5](../papers/Mirrors.pdf#page=5)

![p. 5](../evidence/Mirrors-5-p5.png)

[p. 6](../papers/Mirrors.pdf#page=6)

![p. 6](../evidence/Mirrors-6-p6.png)

SHA-256 · `77d6950bf27b9fd9d6e0b2697981f0230da69a7fcdffa8e253573c818df131a9`
