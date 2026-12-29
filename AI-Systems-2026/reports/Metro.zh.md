[返回目录](../README.md) · [English](Metro.en.md) · 二级

# 八站全互换中，环网两个出口的容量不足以支持与直连网相同的传输时间

**Highly Scalable and Low-Latency Optical Network for Distributed Edge-AI Workloads Based on Wavelength and Path Switching in Multiple Metro Optical Rings**

Chengliang Zhang, Yuyang Liu, Qirui Fan, Anxu Zhang, Xiaoli Huo, Junjie Li, Xiang Liu

[Journal of Lightwave Technology 44(22), November 2026](https://doi.org/10.1109/jlt.2026.3705159) · [完整原件](../papers/Metro.pdf) · [原件来源](https://ieeexplore.ieee.org/ielx8/50/11810782/11569890.pdf?arnumber=11569890) · [Python](../checks/Metro.py)

## 署名与出处

首页将 Qirui Fan 和 Xiang Liu 列在华为香港研究中心。采用 IEEE Xplore 上的期刊排版版。

## 原文定位

第 3 页区分并行环和直连光路，第 4 页图 2 按方向列出每段可用的通道数。第 6 页以每站 N=M−1 个收发器比较全互换，第 8 页重申两种结构的传输时间项相同。第 7 页另述模拟采用的部分连接。

## 核算

令 M=8、N=7，每个站向每一其他站发送独立的 d 比特，令 d=V/M。单个波长的速率为 B，理想直连光路同时发送只需 d/B。把沿环相邻的四站划为一侧，其余四站为另一侧。仅第一侧发往第二侧就有 4×4=16 份数据要跨越边界。两个出口每个方向各有 7 个波长，总单向速率至多为 14B。即使允许完全流水传输，环网也至少要用 16d/(14B)，比 d/B 高约 14.3%。

## 影响与边界

论文说明这是一阶估计，忽略排队和拥塞。这里仅按图示链路总容量计算，差额与数据量成正比，不能全部归入固定时延。例子假设每对站传递不同的数据，不能用聚合代替。它不推翻不同连接和流量设置下的模拟结果。

## 原页摘图

[p. 1](../papers/Metro.pdf#page=1)

![p. 1](../evidence/Metro-1-p1.png)

[p. 3](../papers/Metro.pdf#page=3)

![p. 3](../evidence/Metro-2-p3.png)

[p. 4](../papers/Metro.pdf#page=4)

![p. 4](../evidence/Metro-3-p4.png)

[p. 6](../papers/Metro.pdf#page=6)

![p. 6](../evidence/Metro-4-p6.png)

[p. 6](../papers/Metro.pdf#page=6)

![p. 6](../evidence/Metro-5-p6.png)

[p. 7](../papers/Metro.pdf#page=7)

![p. 7](../evidence/Metro-6-p7.png)

[p. 8](../papers/Metro.pdf#page=8)

![p. 8](../evidence/Metro-7-p8.png)

SHA-256 · `33e6db4520ba3e2c2956c117c70e45a46140a39637d21a1900427d1d02aa127d`
