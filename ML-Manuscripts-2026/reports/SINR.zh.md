[返回目录](../README.md) · [English](SINR.en.md) · 二级

# 高斯函数直接相加，可靠性既可能超过 1，也不一定是二值

**Reconstruction of SINR Maps From Sparse Measurements Using Group Equivariant Non-Expansive Operators**

Lorenzo Mario Amorosa, Francesco Conti, Nicola Quercioli, Flavio Zabini, Tayebeh Lotfi Mahyari, Yiqun Ge, Patrizio Frosini

[IEEE TMLCN 4 (2026) · HAL preprint](https://doi.org/10.1109/tmlcn.2026.3716686) · [完整原件](../papers/SINR.pdf) · [原件来源](https://hal.science/hal-05456540/document) · [Python](../checks/SINR.py)

[Crossref](https://api.crossref.org/works/10.1109/tmlcn.2026.3716686)

## 署名与出处

HAL 预印稿第 2 页标号 3 将 Tayebeh Lotfi Mahyari 和 Yiqun Ge 列在华为加拿大。核查对象为 hal-05456540v1，期刊 DOI 用于查对同题记录。

## 原文定位

PDF 第 7 页式（4）把连续可靠性函数的值域写成 [0,1]，并说明实现中会用像素阵列近似。第 8 页图 4 下方声称，若原始可靠性处处为 1，采样后的可靠性只取 0 或 1。

## 核算

令两个采样点为 (0,0) 和 (σ,0)，可靠性均为 1，σ 为任意正数。在第一点，式（4）的两个贡献分别为 1 和 exp(−1/2)，总和约为 1.60653。即便事先固定两点距离，只要距离有限，第二项始终为正。再取只有一个样本的情形，距它 σ 的未采样点取值为 exp(−1/2) ≈ 0.60653，也不等于 0。

## 影响与边界

把 σ 取小可以使相隔较远的样本之间的尾项很小，不能让连续高斯和严格等于二值指示函数。像素实现若单独设定二值掩模，就可以满足这个条件。反例只说明连续定义与后续假设之间缺少一步，不据此认定图像重建结果有误。

## 原页摘图

[p. 2](../papers/SINR.pdf#page=2)

![p. 2](../evidence/SINR-1-p2.png)

[p. 7](../papers/SINR.pdf#page=7)

![p. 7](../evidence/SINR-2-p7.png)

[p. 8](../papers/SINR.pdf#page=8)

![p. 8](../evidence/SINR-3-p8.png)

SHA-256 · `8bf05c0655b4dbe966053ec1937aa05d0e8d2abc63c2776b59f005fc59d6c5d9`
