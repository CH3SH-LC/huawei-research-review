[返回目录](../README.md) · [English](Blink.en.md) · 二级

# 表 1 的四个卡顿计数均值与十次运行的口径不相容

**When Sampling Lies: Trustworthy Performance Profiling for Flat Workloads with Blink (Operational Systems)**

Rishikesh Devsot, YScope; ChenXing Yang and Yi Fan Yu, YScope and University of Toronto; Prabhdeep Singh Soni, Afshin Arefi, Bryan Chan, and Reza Azimi, Huawei Technologies Canada; Ding Yuan, YScope and University of Toronto

[OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/devsot) · [完整原件](../papers/Blink.pdf) · [出版方原文](https://www.usenix.org/system/files/osdi26-devsot.pdf) · [Python](../checks/Blink.py)

## 署名与出处

第 1 页把 Prabhdeep Singh Soni、Afshin Arefi、Bryan Chan 和 Reza Azimi 列在 Huawei Technologies Canada。

## 原文定位

第 3 页说明默认报告十次运行的均值。第 9 页 §4.2 又明确说表 1 统计十次 C/LPV 运行。表中基线和 Blink 的 Jank4 均值为 0.63 和 0.38，Jank5 为 1.75 和 0.75。

## 核算

每次观测到的卡顿次数为整数。若十次等权，均值必为 0.1 的整数倍，保留两位小数时末位只能是零。四个数都不符合。改用八次作为算术例子，基线 Jank0 至 Jank5 的总数可取 1471、548、113、113、5、14，Blink 可取 1494、634、116、81、3、6。按表格各列的精度四舍五入，这两组数可以同时还原分项、总帧数和百分比。

## 影响与边界

八次仅说明存在另一种吻合的分母，不能确定实际运行次数。如果先做归一化、剔除部分运行或使用不同权重，需要另行交代才能复算。此处不据此判断性能结论或数据来源。

## 原页摘图

[p. 1](../papers/Blink.pdf#page=1)

![p. 1](../evidence/Blink-1-p1.png)

[p. 3](../papers/Blink.pdf#page=3)

![p. 3](../evidence/Blink-2-p3.png)

[p. 9](../papers/Blink.pdf#page=9)

![p. 9](../evidence/Blink-3-p9.png)

SHA-256 · `48b8dd87850304107ff3414c31d1856b6fa9db0b763cd61f6e342b7d2801da6e`
