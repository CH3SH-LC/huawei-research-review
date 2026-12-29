[返回目录](../README.md) · [English](Rebit.en.md) · 二级

# 满足式（5）全部明列条件的连续半群仍可把状态送出单位圆盘

**Markovian Dynamics of Single-Rebit Open Quantum Systems with Applications to Colour Perception**

Michel Berthier, Gabriel Niebel, Edoardo Provenzi

[International Journal of Theoretical Physics 65, 178 (2026) · HAL v3](https://doi.org/10.1007/s10773-026-06379-1) · [完整原件](../papers/Rebit.pdf) · [原件来源](https://hal.science/hal-05043008v3/document) · [Python](../checks/Rebit.py)

## 署名与出处

HAL 版本 hal-05043008v3 的 PDF 第 2 页以标号 3 列明 Gabriel Niebel 同时任职于华为法国。期刊 DOI 只用于查对题录。

## 原文定位

第 4 页式（1）要求状态坐标的平方和不超过 1。第 5 至 7 页给出式（5）的条件和连续半群的参数式，第 9 页式（42）列出剩余不等式，第 20 页命题 5 则要求存在半正定矩阵。

## 核算

取无旋转的 Fₜ(u,v)=(0.75+(u−0.75)exp(−t), v exp(−t/8))。平移后两坐标分别按指数缩放，故 F₀ 是恒等映射，复合时两个时间相加。令 x=exp(−t)，两缩放系数为 x、x^(1/8)，均在 (0,1]，t=0 时平移为零。式（5）前三项非负。式（42）只剩 (9/16)(1−x)²/((1+x)²−x^(1/4))。由凹函数 x^(1/4) 在 x=1/16 的切线界，x^(1/4) ≤ 3/8+2x，故分母至少为 5/8，整个比值至多 0.9。可是初始状态 (0.6,0.8) 在 t=0.2 时的半径平方约为 1.002155，已超出合法范围。

## 影响与边界

式（5）的明列条件不足以保证保留状态空间。命题 5 能排除这个例子，因为式（130）要求 α₂₂+α₃₃=1/2、α₁₁+α₃₃=1/16、α₂₃=−3/16。若对角元非负，则 α₂₂α₃₃ 至多为 1/32，小于 α₂₃²=9/256，违反半正定性。反例针对两套判据的等价性，并没有把这个映射当作有效的量子通道。

## 原页摘图

[p. 2](../papers/Rebit.pdf#page=2)

![p. 2](../evidence/Rebit-1-p2.png)

[p. 4](../papers/Rebit.pdf#page=4)

![p. 4](../evidence/Rebit-2-p4.png)

[p. 5](../papers/Rebit.pdf#page=5)

![p. 5](../evidence/Rebit-3-p5.png)

[p. 6](../papers/Rebit.pdf#page=6)

![p. 6](../evidence/Rebit-4-p6.png)

[p. 7](../papers/Rebit.pdf#page=7)

![p. 7](../evidence/Rebit-5-p7.png)

[p. 9](../papers/Rebit.pdf#page=9)

![p. 9](../evidence/Rebit-6-p9.png)

[p. 20](../papers/Rebit.pdf#page=20)

![p. 20](../evidence/Rebit-7-p20.png)

SHA-256 · `3c81d909f725363097fc4d9075d46e74281e26bb6d594d9282bf14330e8b4ba6`
