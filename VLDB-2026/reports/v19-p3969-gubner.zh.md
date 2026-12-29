[返回目录](../README.md) · [English](v19-p3969-gubner.en.md) · 二级

# 同一轮 22 条查询的总耗时给出 11.46 倍加速，正文写 9 倍

**Hermes at Scale: Powering Distributed Queries with a Unified Memory Fabric**

Tim Gubner, Matheus Nerone, Diego Tomé, Vitor Oliveira, Rune Humborstad, Manyi Lu

[PVLDB 19(12): 3969 - 3981](https://doi.org/10.14778/3827998.3828009) · [完整原件](../papers/v19-p3969-gubner.pdf) · [出版方原文](https://www.vldb.org/pvldb/vol19/p3969-gubner.pdf) · [Python](../checks/v19-p3969-gubner.py)

## 署名与出处

第 1 页 Tim Gubner、Matheus Nerone 等署名 Huawei Europe。出版页 3969–3981。

## 原文定位

第 10 页表 2 和第 11 页 Open-Source Systems。文中以四节点 TPC-H SF100 热缓存的 22 条查询为一组，对 SparkSQL 明确按总耗时计算，随后称相对 TiFlash 总体快 9 倍。

## 核算

逐条相加，Hermes 用时 6.80 秒，TiFlash 用时 77.93 秒，与表末合计一致。两者之比为 11.4603。合计各允许 0.005 秒的舍入误差，仍在 11.45–11.48 之间。逐查询加速比的算术均值为 12.63，几何均值为 7.43，均不能重现 9。表末 TiFlash 倍数栏印为 12，也不等于显示总数之比按最近整数舍入的结果。

## 影响与边界

按正文相邻比较采用的总耗时口径，实际优势大于 9 倍。Hermes 的领先方向不变。若作者另用加权口径或其他轮次，应注明计算所用数据。这里不推断未报告的运行时间。

## 原页摘图

[p. 1](../papers/v19-p3969-gubner.pdf#page=1)

![p. 1](../evidence/v19-p3969-gubner-1-p1.png)

[p. 10](../papers/v19-p3969-gubner.pdf#page=10)

![p. 10](../evidence/v19-p3969-gubner-2-p10.png)

[p. 11](../papers/v19-p3969-gubner.pdf#page=11)

![p. 11](../evidence/v19-p3969-gubner-3-p11.png)

SHA-256 · `b15f793f289a7ef893db2e2a8b8394f2fc0a64a6755a41b9e065e1fb3bd0d158`
