[返回目录](../README.md) · [English](HiePlace.en.md) · 二级

# 表 II 中十块可比电路板的合计成本高出 4%，与正文所述下降 18% 方向相反

**HiePlace: Efficient Hierarchical PCB Placement**

Shanyi Li, Zhen Zhuang, Mingyu Liu, Weihua Sheng, Bei Yu, Tsung-Yi Ho

[IEEE TCAD 45(1), January 2026](https://doi.org/10.1109/tcad.2025.3580511) · [完整原件](../papers/HiePlace.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~byu/papers/J156-TCAD2026-HiePlace.pdf) · [Python](../checks/HiePlace.py)

## 署名与出处

首页列 Mingyu Liu 所属单位为华为云，Weihua Sheng 所属单位为华为海思。香港中文大学存档的 IEEE 版于 2025 年在线发表，编入 2026 年 1 月刊。

## 原文定位

PDF 第 10 页（期刊第 437 页），表 II 三栏 Cost、末行 Ratio 及左栏结果分析。[25] 在 PCB11 至 PCB15 均标为 N/A。

## 核算

只取 PCB1 至 PCB10，HiePlace 与 [25] 的成本总数分别为 148558 和 142844，前者高 4.00%。逐板以 [25] 为基数算变化率再平均，前者高 14.91%。以 PCB10 为例，6495 升至 18723，单板多出的 12228 已超过十板的净差。表末 0.52 减 0.34 恰为 0.18，但这是两项比值之差。即使分母相同，相对降幅也应再除以 0.52。

## 影响与边界

双方都有解时，两种算法的平均成本比较均不支持降幅 18%。HiePlace 在十板中有八板成本较低，还能解出其余五板。另一个对照 [29] 加人工辅助在全部十五板上有解，相比该对照总成本降低约 66% 可以复算。

## 原页摘图

[p. 1](../papers/HiePlace.pdf#page=1)

![p. 1](../evidence/HiePlace-1-p1.png)

[p. 10](../papers/HiePlace.pdf#page=10)

![p. 10](../evidence/HiePlace-2-p10.png)

[p. 10](../papers/HiePlace.pdf#page=10)

![p. 10](../evidence/HiePlace-3-p10.png)

SHA-256 · `09c69ab282df6fca087a76026a19ab330fdf21d87593152cde4af133ba2588bc`
