[返回目录](../README.md) · [English](SSDO.en.md) · 二级

# 两条路径共用一条链路时，算法 3 可以错过最优分流

**A Fast Solver-Free Algorithm for Traffic Engineering in Large-Scale Data Center Network**

Yingming Mao, Xi'an Jiaotong University and Shanghai Innovation Institute; Qiaozhu Zhai, Xi'an Jiaotong University; Ximeng Liu, Shanghai Jiao Tong University; Zhen Yao and Xia Zhu, Huawei; Yuzhou Zhou, Xi'an Jiaotong University

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/mao) · [完整原件](../papers/SSDO.pdf) · [出版方原文](https://www.usenix.org/system/files/nsdi26-mao.pdf) · [Python](../checks/SSDO.py)

## 署名与出处

第 1 页列出 Zhen Yao 和 Xia Zhu 的单位为 Huawei。

## 原文定位

第 9 页把三跳及以上的路径交给路径版算法。第 17 页附录 A 的式 (11) 对经过同一链路的流量求和。第 18 页算法 3 称输出为最优分流比，计算剩余利用率时却逐条路径向同一个 R[e] 赋值。

## 核算

只有一对源宿，需求为 1。两条三跳路径共用容量为 4 的首段，之后各自经过两个独占链路，第一条路径独占链路容量均为 1，第二条均为 4。第一条走 x 时最大利用率为 max(1/4, x, (1−x)/4)。取 x=1/4 即达到不可再降的 1/4。初始均分时共享段利用率为 1/4。两次赋值各只减去 1/8，故 R[e]=1/8，独占段残量为零。试探值 u 在 0.30 附近时，两条路径的上限是 u 和 4u−1/2，和在 0.30 处达到 1。二分并归一化后第一条路径约分到 0.30，实际最大利用率约 0.30，比可达的 0.25 高约 20%。

## 影响与边界

这里按末段路径集合 Pij 指当前源宿的候选集，并采用允许的均分初值。无论循环顺序如何，共享段的两次赋值都一样。结论限于附录所印路径子问题，不能据此推断作者程序、无共享段的两跳情形或整体实验结果。

## 原页摘图

[p. 1](../papers/SSDO.pdf#page=1)

![p. 1](../evidence/SSDO-1-p1.png)

[p. 9](../papers/SSDO.pdf#page=9)

![p. 9](../evidence/SSDO-2-p9.png)

[p. 17](../papers/SSDO.pdf#page=17)

![p. 17](../evidence/SSDO-3-p17.png)

[p. 17](../papers/SSDO.pdf#page=17)

![p. 17](../evidence/SSDO-4-p17.png)

[p. 18](../papers/SSDO.pdf#page=18)

![p. 18](../evidence/SSDO-5-p18.png)

SHA-256 · `2e15ea55c21e72508177d758dffef047c49bf23e88297cb1c80a374dbdcc679a`
