[返回目录](../README.md) · [English](TBM.en.md) · 二级

# 算法 2 在同一轮反复覆盖已收到的消息

**Tensor-Based Modulation-Enabled Signaling for Massive Unsourced Random Access in Cell-Free Networks**

Ala Baccar, Sofiane Kharbech, Alexis Decurninge, Joumana Farah, Eric Pierre Simon

[IEEE Access 14 (2026)](https://doi.org/10.1109/access.2026.3731346) · [完整原件](../papers/TBM.pdf) · [原件来源](https://hal.science/hal-05746871/document) · [Python](../checks/TBM.py)

## 署名与出处

带有 HAL 封面的 IEEE 版本在 PDF 第 2 页将 Ala Baccar、Sofiane Kharbech、Alexis Decurninge 列在华为法国研发中心。

## 原文定位

PDF 第 8 页式（19）至（20）与 C 节的 Rₗ ≤ Kₐ，第 9 页算法 2 第 3、9、13、14 行、漏检概率定义和右下单轮设置，第 10 页图 5 左图。

## 核算

首轮开始时，每个接入点上一轮的集合为空。若候选消息 A、B 依次通过校验，第 13 行先写入空集与 {A} 的并，再写入空集与 {B} 的并。循环结束只剩 B。若无候选通过，本轮集合还缺少初始化。这样，12 个接入点在一轮内最多上报 12 条消息。门槛为 1 时，每条保留消息至少需两个接入点报告，最多保留 6 条。实验设 Rₗ=30，所以 Kₐ 至少为 30。若活跃用户的消息各不相同，漏检率至少为 1−6/30=0.80，图 5 列 0.081。

## 影响与边界

即便不假设各用户消息不同，A、B 两条合法消息的例子也说明伪代码没有累积同轮结果。0.80 是不同消息条件下的下界。先复制上一轮集合，再把每条合法消息并入本轮集合可以避免覆盖。未据此判断真实程序如何实现或图中测量是否正确。

## 原页摘图

[p. 2](../papers/TBM.pdf#page=2)

![p. 2](../evidence/TBM-1-p2.png)

[p. 8](../papers/TBM.pdf#page=8)

![p. 8](../evidence/TBM-2-p8.png)

[p. 8](../papers/TBM.pdf#page=8)

![p. 8](../evidence/TBM-3-p8.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-4-p9.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-5-p9.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-6-p9.png)

[p. 10](../papers/TBM.pdf#page=10)

![p. 10](../evidence/TBM-7-p10.png)

SHA-256 · `16dfad020d6c412b23187c50ca3d9031263960ec8116cdde22c259d51b01744f`
