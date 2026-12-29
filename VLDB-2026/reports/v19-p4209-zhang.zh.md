[返回目录](../README.md) · [English](v19-p4209-zhang.en.md) · 二级

# 表 7 的银行负载在 T3 上降低了抖动，但吞吐量也下降了约 6.26%

**A Unified Bandwidth Orchestration Framework for Hierarchical Data Storage Systems**

Ji Zhang, Li Liu, André Brinkmann, Giovanni Cherubini, Zhu Xiangyu, Shai Bergman, Ke Zhou

[PVLDB 19(12): 4209 - 4222](https://doi.org/10.14778/3827998.3828027) · [完整原件](../papers/v19-p4209-zhang.pdf) · [出版方原文](https://www.vldb.org/pvldb/vol19/p4209-zhang.pdf) · [Python](../checks/v19-p4209-zhang.py)

## 署名与出处

第 1 页 Giovanni Cherubini、Shai Bergman 等署名 Huawei Technologies Switzerland。出版页 4209–4222。

## 原文定位

第 11 页右栏顶部称 W6-a/T3 抖动由 38.6% 降至 11.2%，同时没有吞吐损失，前一句称 W6-c 在各层的抖动降幅都超过 50%。对照第 12 页表 7 的 Mix.+DDA 与 Mix.+DDA+PASCAL。

## 核算

W6-a/T3 的两行正好对应上述两项抖动值。吞吐量由 6753.2 降至 6330.7 MB/s，减少 422.5 MB/s，相对降幅 6.256%。尾延迟从 21.4 降至 16.6 毫秒。W6-c/T3 的抖动从 28.6% 降至 15.2%，相对下降 46.85%。即使每项允许 0.05 个百分点的舍入误差，降幅仍低于 50%。

## 影响与边界

表 7 支持两种负载的稳定性改善，但银行负载在这一层存在吞吐代价，推理负载的降幅也有例外。其他层的收益不能代替 T3 的配对比较。点估计不足以判断统计显著性。

## 原页摘图

[p. 1](../papers/v19-p4209-zhang.pdf#page=1)

![p. 1](../evidence/v19-p4209-zhang-1-p1.png)

[p. 11](../papers/v19-p4209-zhang.pdf#page=11)

![p. 11](../evidence/v19-p4209-zhang-2-p11.png)

[p. 12](../papers/v19-p4209-zhang.pdf#page=12)

![p. 12](../evidence/v19-p4209-zhang-3-p12.png)

SHA-256 · `76bdaaaeaf8ff5a945e3e98ad5fd660c48a5fad3f0afcd77398573130591e810`
