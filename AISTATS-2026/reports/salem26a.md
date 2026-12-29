[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# Bandits in Flux: Adversarial Constraints in Dynamic Environments

AISTATS 2026 · salem26a · [PMLR 300, pp. 4969-4977](https://proceedings.mlr.press/v300/salem26a.html) · [完整定稿 / Full paper](../papers/salem26a.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v300/main/assets/salem26a/salem26a.pdf) · [OpenReview](https://openreview.net/forum?id=owSVNdQ3Hi)

**首页署名 / Affiliation, p. 1**　Tareq Si Salem → Paris Research Center, Huawei Technologies

**PDF 页序 / PDF pages**　[p. 1](../papers/salem26a.pdf#page=1) · [p. 3](../papers/salem26a.pdf#page=3) · [p. 4](../papers/salem26a.pdf#page=4) · [p. 5](../papers/salem26a.pdf#page=5) · [p. 6](../papers/salem26a.pdf#page=6) · [p. 8](../papers/salem26a.pdf#page=8) · [p. 19](../papers/salem26a.pdf#page=19) · [p. 24](../papers/salem26a.pdf#page=24) · [p. 25](../papers/salem26a.pdf#page=25)

<a id="zh"></a>

## 损失变化总量为 1，仍无法同时保证次线性遗憾与次线性约束违反

**一级 · 主要理论命题或其证明需要限定**

第 6 页定理 1 和第 8 页定理 2 的遗憾上界都取两项中的较小者。按第 4 页式（7），时间变化量 V_T 只统计损失向量 f_t 的变化。V_T = 1 时，两定理分别给出忽略对数因子后 T^(2/3) 和 T^(7/9) 量级的遗憾上界，且都给出 √T 量级的约束违反上界。下面构造一个两臂实例族。对任意策略，都能从中选出一个预先固定的序列，使式（4）的期望遗憾与式（5）的期望约束违反之和至少为 T/60。

反例允许策略事先知道准确的路径长度、损失变化量和分组方式。它针对两条定理中单靠损失变化量就可得到的联合保证。这里的比较序列路径长是线性的，因此反例不能排除另行建立只依赖路径长度的上界。以下推导使用原文带符号的累积约束值。

### 两臂、三轮一组

取 T = 3B。设 q 为策略选第一臂的概率，分布为 (q,1−q)。每轮给定三个数 u、a、b，令损失向量 f = (0,b)，约束向量 g = (a(1−u),−au)。期望损失为 b(1−q)，约束值为 a(q−u)。所有 a、b 均为正，故当轮可行域为 q ≤ u，唯一最优选择是 q = u，正是第 4 页式（3）的逐轮比较对象。

| 组内轮次 | u | a | b |
| --- | --- | --- | --- |
| 第 1 轮 | 1/4 | b | 1 |
| 第 2 轮，情形甲 | 1/4 | 6/5 | 1 |
| 第 2 轮，情形乙 | 3/4 | 4/5 | 1 |
| 第 3 轮 | 3/4 | b | 1 |

例外仅有全程首轮和末轮，两轮都把 a、b 同时设为 1/2。各组中轮的甲乙在游戏开始前独立等概率选定。第 3 页的反馈在选臂之后才揭示。所有损失在 [0,1] 内，约束各分量在 [−1,1] 内。始终选第二臂可保证 g ≤ −1/8，满足假设 1、2。

按第 4 页式（6）、（7），相邻轮间只有损失的第二分量改变两次，每次变化 1/2，故 V_T = 1。比较分布的相邻距离为 2|Δu|，每组内部贡献 1，每两组之间再贡献 1，故 P_T = 2B−1。若按印刷上限计算至 T+1，令最后一轮重复即可。两项统计量对所有甲乙组合完全相同，按假设 3 预先告知策略也不会泄露中轮的选择。

### 为何至少有一项不能次线性增长

一轮内，期望遗憾为 b(u−q)，加上约束值后得到 (a−b)(q−u)。每组首尾轮均为零。给定中轮前的历史，策略选第一臂的概率 q 与尚未揭示的甲乙选择独立。两种情形等权平均给出

```
½ × [(q − 1/4)/5 − (q − 3/4)/5] = 1/20。
```

故 B 组平均总和为 B/20 = T/60。对全部事先固定的序列取平均能达到这个值，就至少有一个固定序列使策略自身的期望总和不低于它。其中至少一项不低于 T/120。对任意大的 B 都有这样的序列，与两项同时有次线性上界矛盾。

### 证明中失效的一步

第 24 页式（124）要求比较点逐轮可行。第 25 页式（135）却用损失向量的变化控制同一批次内不同时刻最优点的损失差。在一个内部组里，取第一轮的最优点 q = 1/4，到第三轮时它比当轮最优点 q = 3/4 多付 1/2。该组和相邻前一轮的损失向量都为 (0,1)，因此式（135）右侧为零。反向移用第三轮的点又会违反第一轮约束。这个问题出在可行域变化，与舍入无关。

### 独立核对引理 3

第 6 页式（17）及第 19 页引理 16 还声称对偶变量逐轮不超过 Ω。另取两臂固定损失 (0,1)、固定约束 (1,−1)，ρ = 1，T = 10⁸，γ = 10⁻⁴，η = μ = 1/(324·10⁴)。此时 Ω = ln(10⁴) + 3η + μ/2 + 9 ≈ 18.21034，满足 η ≤ Ω⁻²。第 5 页算法 1 将每臂概率下限设为 γ，故连续 T−1 轮选到第一臂的概率至少为 γ^(T−1) > 0。该事件上，按第 10 行更新，λ_T = (T−1)μ ≈ 30.8642，超过 Ω。期望漂移不推出对每条轨迹的硬界。这个例子不反驳仅关于期望的界。

<a id="en"></a>

## Loss variation of one still precludes simultaneous sublinear regret and violation in general

**Tier 1 · Main theoretical claim or proof requires qualification**

The regret bounds in Theorem 1 on p. 6 and Theorem 2 on p. 8 both take the smaller of two terms. Temporal variation V_T in Eq. (7) on p. 4 counts changes only in the loss vectors f_t. At V_T = 1, the respective regret bounds scale at most as T^(2/3) and T^(7/9) up to logarithms. Both violation bounds scale as √T up to logarithms. In the two-arm family below, every policy has a fixed, preselected sequence on which expected regret in Eq. (4) plus expected violation in Eq. (5) is at least T/60.

The policy may know the precise path length, loss variation and block structure in advance. The counterexample addresses the joint guarantee obtained from loss variation alone. Its comparator path length grows linearly and therefore leaves open separate bounds based on path length. The calculation uses the paper’s signed cumulative constraint.

### Two arms in blocks of three rounds

Take T = 3B. Let the policy play the first arm with probability q, using distribution (q,1−q). For numbers u, a and b choose losses f = (0,b) and constraints g = (a(1−u),−au). The expected loss is b(1−q) and the constraint value is a(q−u). Both a and b are positive. Feasibility requires q ≤ u. The unique per-round optimum is q = u, giving precisely the comparator in Eq. (3) on p. 4.

| Position in block | u | a | b |
| --- | --- | --- | --- |
| First round | 1/4 | b | 1 |
| Middle round, case A | 1/4 | 6/5 | 1 |
| Middle round, case B | 3/4 | 4/5 | 1 |
| Last round | 3/4 | b | 1 |

Only the first and last rounds of the entire horizon differ from this table. Set a = b = 1/2 in both. Draw the middle cases independently with equal probabilities before play begins. The feedback model on p. 3 reveals the current observation after the policy acts. All losses are in [0,1] and both components of g are in [−1,1]. The second arm always gives g ≤ −1/8, satisfying the common strict feasibility requirement in Assumptions 1–2.

For Eqs. (6) and (7) on p. 4 the second loss component changes twice by 1/2, so V_T = 1. The distance between successive comparator distributions is 2|Δu|, giving one unit inside each block and one at each block boundary. Thus P_T = 2B−1. To evaluate the printed sums through T+1, repeat the last round. Both statistics are identical across every sequence of middle cases. Giving them to the policy under Assumption 3 reveals no information about those cases.

### Why the two bounds cannot hold together

The per-round expected regret is b(u−q). Adding the constraint value gives (a−b)(q−u), zero at either end of every block. Conditional on the history before a middle round, the policy’s q is independent of the hidden choice. The two cases average to

```
½ × [(q − 1/4)/5 − (q − 3/4)/5] = 1/20.
```

The sum averaged over the preselected sequences is B/20 = T/60. At least one fixed sequence therefore gives a sum of policy expectations at least this large, with at least one term at least T/120. Such sequences exist for arbitrarily large B, contradicting simultaneous sublinear upper bounds.

### Where the proof fails

Equation (124) on p. 24 requires feasibility at each time. Equation (135) on p. 25 bounds the loss gap between optima at two times in a batch by changes in the loss vectors. Take an interior three-round block. Its first optimum q = 1/4 incurs 1/2 more loss in the third round than that round’s optimum q = 3/4. The loss vector is (0,1) throughout the block and the preceding round, so the right side of Eq. (135) is zero for this batch. Moving the third optimum back to the first round violates feasibility. The feasible sets have changed even though the losses have not.

### A separate check of Lemma 3

Equation (17) on p. 6 and Lemma 16 on p. 19 also assert a uniform bound Ω on the dual iterates. Take constant losses (0,1), constraints (1,−1), ρ = 1, T = 10⁸, γ = 10⁻⁴ and η = μ = 1/(324·10⁴). Then Ω = ln(10⁴) + 3η + μ/2 + 9 ≈ 18.21034 and η ≤ Ω⁻². Algorithm 1 on p. 5 keeps each arm’s probability at least γ. Playing the first arm throughout the first T−1 rounds therefore has probability at least γ^(T−1) > 0. On this event line 10 gives λ_T = (T−1)μ ≈ 30.8642, exceeding Ω. Expected drift cannot establish this pathwise bound. The example leaves expectation-only bounds open.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_salem26a`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_salem26a` in [checks.py](../checks.py). Run from the AISTATS directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py salem26a
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `613b8f1d32d0ce2ba2b52b4c1082722ef8a650ed6e511cd0074a0125cb722efa`
