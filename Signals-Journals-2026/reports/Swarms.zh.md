[返回目录](../README.md) · [English](Swarms.en.md) · 二级

# 按式（39）同时发送 K 个用户流，单阵元功率合计为预算的 K 倍

**Satellite Swarms for Direct-to-Cell Networks: A Distribution–Performance Tradeoff Analysis**

Xavier Artiga, Marius Caus, Ana I. Perez-Neira, Yerassyl Akhmetkaziyev, Malte Schellmann

[IEEE OJ-COMS 7 (2026)](https://doi.org/10.1109/ojcoms.2026.3735123) · [完整原件](../papers/Swarms.pdf) · [原件来源](https://zenodo.org/records/24101166/files/Satellite%20Swarms%20for%20Direct-to-Cell%20Networks:%20A%20Distribution%E2%80%93Performance%20Tradeoff%20Analysis.pdf) · [Python](../checks/Swarms.py)

## 署名与出处

首页标号 3 将 Yerassyl Akhmetkaziyev 与 Malte Schellmann 列在华为德国研究中心。原件为 Zenodo 存档的 IEEE 排版版。

## 原文定位

PDF 第 7 页式（24）把同一子载波上的其他用户流功率计入干扰。第 9 页给出每个阵元所接放大器的发射功率 Pₑ，第 11 页式（39）给出 MRT 系数，第 12 页定义无调度情形，第 13 页给出 −4.6 dBW，第 16 页举出 300 用户 MRT 场景。

## 核算

按式（39），相位因子模长为 1。任一阵元给每个用户在每个子载波上的系数模平方都是 Pₑ/Nsc。按式（24）的功率相加口径，对全部 Nsc 个子载波求和得到每个用户占 Pₑ。若同一资源有 K 个同时发送的独立单位功率数据流，就合计为 KPₑ。Pₑ=10^(−4.6/10) W≈0.347 W。以无调度的 300 个并发流为例，单阵元约为 104 W。

## 影响与边界

这是无调度下按印刷式计算的条件结果。若在符号功率中另除以 K，或对 MRT 权重另除以 √K，可以恢复相同阵元预算，但式（24）、（39）未展示这一步。若有时分调度，应使用当时的并发数。这里不把 104 W 当作任何一次仿真的实际记录，也未检验其他波束成形方法。

## 原页摘图

[p. 1](../papers/Swarms.pdf#page=1)

![p. 1](../evidence/Swarms-1-p1.png)

[p. 7](../papers/Swarms.pdf#page=7)

![p. 7](../evidence/Swarms-2-p7.png)

[p. 9](../papers/Swarms.pdf#page=9)

![p. 9](../evidence/Swarms-3-p9.png)

[p. 11](../papers/Swarms.pdf#page=11)

![p. 11](../evidence/Swarms-4-p11.png)

[p. 12](../papers/Swarms.pdf#page=12)

![p. 12](../evidence/Swarms-5-p12.png)

[p. 13](../papers/Swarms.pdf#page=13)

![p. 13](../evidence/Swarms-6-p13.png)

[p. 13](../papers/Swarms.pdf#page=13)

![p. 13](../evidence/Swarms-7-p13.png)

[p. 16](../papers/Swarms.pdf#page=16)

![p. 16](../evidence/Swarms-8-p16.png)

SHA-256 · `88b1e8ba9d664a83cb6dce8e71834b93670b9aaa8e1b27f3c3f2c744bb4dfab8`
