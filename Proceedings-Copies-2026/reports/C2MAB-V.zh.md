[返回目录](../README.md) · [English](C2MAB-V.en.md) · 一级

# 算法允许缩小探索半径，此时定理 1 的有限轮遗憾上界有反例

**Constraint-Aware Combinatorial Bandits: Theoretical Foundations and Network Applications**

Xiangxiang Dai, Jin Li, Xutong Liu, Anqi Yu, John C.S. Lui

[INFOCOM 2026](https://doi.org/10.1109/infocom59046.2026.11571205) · [完整原件](../papers/C2MAB-V.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~cslui/PUBLICATION/Constraint-Aware_Combinatorial_Bandits_Theoretical_Foundations_and_Network_Applications.pdf) · [Python](../checks/C2MAB-V.py)

## 署名与出处

第 1 页 Anqi Yu 的上标 4 对应 Huawei Technologies Co., Ltd.。核查件为香港中文大学作者网页上的 IEEE Xplore 版本，页边印有 INFOCOM 2026 和 DOI。下文按 PDF 页码定位。

## 原文定位

第 3 页式 (2) 定义期望遗憾。第 4 页定义 1 对松弛和舍入方法提出四项要求。第 5 页算法 1 允许 αw、αc 取 (0,1] 中的值，第 7 行把奖励置信半径乘以 αw。定理 1 式 (5) 是带明确系数的有限轮不等式。其证明在式 (6) 前却直接把估计值加上完整半径当作算法使用的上界，忽略了缩放。第 6 页另行讨论渐近阶。第 8 页实验也区分不同探索系数。未见定理要求 αw=1 或允许式 (5) 再乘未写出的常数。

## 核算

**设定。** 两臂中每轮只选一个，观测所选臂的奖励和成本。两臂各轮独立，奖励为伯努利变量，均值依次为 3/4 和 1/2。成本恒为零，预算为 1。线性奖励单调，Lipschitz 常数 B=1。L=2，K=1，完整观测所选臂的概率 p*=1，最大奖励不超过 1。可行集的凸包是二维概率单纯形。线性松弛取最大分量即可精确求解，近似比 α=1。按两分量概率选择单臂，保持边际概率，顶点处等于原目标，舍入前后期望相等，满足定义 1。这里的近似比与探索系数是两个不同的量。

**初始化与选择。** 取 T=100,000,000，δ=0.001，αw=αc=0.01。按算法第 2 行用每臂各一次观测初始化，未选臂保留统计量。初值为 (0,1) 的概率是 1/8。只要第一臂不再被选，其计数就是 1，整个时段内的乐观奖励至多为 0.01√(ln(2π²T³/(3δ))/2)≈0.0566。

**持续错选的概率。** 条件于上述初值，预先为第二臂排好独立样本。再取 n 个后，连同初始的 1，均值在 n≤9 时至少为 0.1。n≥10 时，若该均值低于 0.1，后续 n 个样本的均值必低于 0.1。按 Hoeffding 不等式，固定 n 的概率至多 exp(−2n(0.5−0.1)²)=exp(−0.32n)。从 10 起对所有 n 求和，上界为 exp(−3.2)/(1−exp(−0.32))≈0.14885。因此以至少 (1−0.14885)/8 的无条件概率，第二臂的乐观值始终至少为 0.1，第一臂始终不及它。由归纳，每轮都选择第二臂。

**比较。** 因每次选择先于当轮独立奖励，式 (2) 等于均值差 1/4 乘第二臂的期望选择次数。用未取整的概率界，期望遗憾至少为 2,659,849。将上述常数代入式 (5)，右端至多为 2√(4T ln(4π²T³/(3δ)))+2+δT，约 421,864。下界已超过上界。

## 影响与边界

这推翻了按算法所列整个参数范围理解的式 (5)。若只对完整探索半径给出保证，就需要明确该限制。本例未检验 αw=1 的情形，也不直接否定其他渐近界或实测结果。T 只是公式中的数值，脚本没有逐轮模拟。

## 原页摘图

[p. 1](../papers/C2MAB-V.pdf#page=1)

![p. 1](../evidence/C2MAB-V-1-p1.png)

[p. 1](../papers/C2MAB-V.pdf#page=1)

![p. 1](../evidence/C2MAB-V-2-p1.png)

[p. 2](../papers/C2MAB-V.pdf#page=2)

![p. 2](../evidence/C2MAB-V-3-p2.png)

[p. 3](../papers/C2MAB-V.pdf#page=3)

![p. 3](../evidence/C2MAB-V-4-p3.png)

[p. 4](../papers/C2MAB-V.pdf#page=4)

![p. 4](../evidence/C2MAB-V-5-p4.png)

[p. 5](../papers/C2MAB-V.pdf#page=5)

![p. 5](../evidence/C2MAB-V-6-p5.png)

[p. 6](../papers/C2MAB-V.pdf#page=6)

![p. 6](../evidence/C2MAB-V-7-p6.png)

[p. 8](../papers/C2MAB-V.pdf#page=8)

![p. 8](../evidence/C2MAB-V-8-p8.png)

SHA-256 · `d6d8a312b449e2f93dd1b9489b345848e72b55dabebd3ffafa94ea1030ddde5e`
