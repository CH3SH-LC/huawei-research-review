[返回目录](../README.md) · [English](Tensor.en.md) · 二级

# 式（13）的三个独立求和只能生成秩至多为一的张量

**Tensor Decompositions for Signal Processing: Theory, Advances, and Applications**

Neriman Tokcan, Shakir Showkat Sofi, Van Tien Pham, Clémence Prévost, Sofiane Kharbech, Baptiste Magnier, Thanh Phuong Nguyen, Yassine Zniyed, Lieven de Lathauwer

[Signal Processing 238, 110191 (2026) · HAL v2 (2025)](https://doi.org/10.1016/j.sigpro.2025.110191) · [完整原件](../papers/Tensor.pdf) · [原件来源](https://hal.science/hal-05135784/document) · [Python](../checks/Tensor.py)

## 署名与出处

HAL 的 2025 年 7 月 20 日 v2 稿在 PDF 第 2 页以标号 g 将 Sofiane Kharbech 列在华为法国研发中心。封面另列 2026 年期刊记录，此处只核对所附旧稿。

## 原文定位

第 8 页式（6）用同一列号做 CP 分解，第 9 页式（7）给每组列号配一个核心系数。第 15 页第 2.3 节式（13）介绍高光谱超分辨率模型，正文随后联系到耦合 CP 分解。

## 核算

式（13）的 i、j、k 分别遍历三个矩阵的列，没有核心系数。由外积的分配律，这个三重和等于三个列和向量的外积，最多秩一。取 A、B、E 均为二阶单位矩阵。三重和的八个元素全为 1。按式（6）用单位权重、或按式（7）用单位超对角核心时，只有 (1,1,1) 和 (2,2,2) 为 1。

## 影响与边界

因此这条三重和无法表示旁文提到的多分量 CP 模型。若特意把右端的 I 理解为全 1 核心，等号可以成立，但模型依然退化为至多秩一。这里只核查综述中的表达式，不能据此判断被综述算法的实现。

## 原页摘图

[p. 2](../papers/Tensor.pdf#page=2)

![p. 2](../evidence/Tensor-1-p2.png)

[p. 8](../papers/Tensor.pdf#page=8)

![p. 8](../evidence/Tensor-2-p8.png)

[p. 9](../papers/Tensor.pdf#page=9)

![p. 9](../evidence/Tensor-3-p9.png)

[p. 15](../papers/Tensor.pdf#page=15)

![p. 15](../evidence/Tensor-4-p15.png)

SHA-256 · `efa7470335b03953cc1b66bdac15d1cdb42c8441b1379889a18ef119c32d41af`
