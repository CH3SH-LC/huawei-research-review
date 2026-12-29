[Index](../index.en.md) · [中文](C2MAB-V.zh.md) · Tier 1

# Scaling the exploration radius as allowed by Algorithm 1 can violate the finite-horizon bound in Theorem 1

**Constraint-Aware Combinatorial Bandits: Theoretical Foundations and Network Applications**

Xiangxiang Dai, Jin Li, Xutong Liu, Anqi Yu, John C.S. Lui

[INFOCOM 2026](https://doi.org/10.1109/infocom59046.2026.11571205) · [Full text](../papers/C2MAB-V.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~cslui/PUBLICATION/Constraint-Aware_Combinatorial_Bandits_Theoretical_Foundations_and_Network_Applications.pdf) · [Python](../checks/C2MAB-V.py)

## Affiliation and source

Page 1 links Anqi Yu to affiliation 4, Huawei Technologies Co., Ltd. This IEEE Xplore copy on a Chinese University of Hong Kong author page bears the INFOCOM 2026 imprint and DOI. Page numbers refer to the PDF.

## Where to look

Equation (2) on page 3 defines expected regret. Definition 1 on page 4 gives four relaxation and rounding requirements. Algorithm 1 on page 5 permits αw and αc in (0,1]. Line 7 scales the reward confidence radius by αw. Theorem 1 gives explicit finite-horizon coefficients in (5). Immediately before (6) its proof identifies the estimated mean plus the full radius with the algorithm’s upper estimate, omitting the scale factor. Page 6 separately discusses asymptotic order. Page 8 varies exploration parameters. The theorem states neither a restriction to αw=1 nor an unspecified multiplier for (5).

## Calculation

**Instance.** Choose one of two arms each round and observe its reward and cost. Rewards are independent Bernoulli draws across arms and rounds with means 3/4 and 1/2. Costs are zero and the budget is 1. The linear reward is monotone with Lipschitz constant B=1. Here L=2, K=1, the selected arm is observed with probability p*=1 and reward is at most 1. The relaxation is a probability simplex on two arms. Maximizing the linear objective by choosing its largest coefficient is exact, so the approximation ratio α=1. Sampling an arm with the two component probabilities preserves marginals. The objective agrees at the vertices and expected reward is unchanged by rounding. This meets Definition 1. The approximation ratio is distinct from the exploration coefficient.

**Initialization and choice.** Set T=100,000,000, δ=0.001 and αw=αc=0.01. Read line 2 as initializing with one observation per arm and retain statistics of unselected arms. Initial observations (0,1) have probability 1/8. Until the first arm is selected again its count stays one and its optimistic value throughout the horizon is at most 0.01√(ln(2π²T³/(3δ))/2)≈0.0566.

**Persistence.** Conditional on this initialization, preassign an independent sequence to the second arm. Its average including the initial one is at least 0.1 after n≤9 further samples. For n≥10, falling below 0.1 requires the mean of the n fresh samples alone to be below 0.1. Hoeffding’s inequality bounds this probability at fixed n by exp(−2n(0.5−0.1)²)=exp(−0.32n). Summing over all n from 10 onward gives at most exp(−3.2)/(1−exp(−0.32))≈0.14885. Thus with unconditional probability at least (1−0.14885)/8, the second arm’s optimistic value always stays at least 0.1. By induction, the first arm never catches up and the second is chosen every round.

**Comparison.** Choices precede the independent current rewards. Equation (2) therefore equals the mean gap 1/4 times the expected number of second-arm pulls. With the unrounded probability bound this gives expected regret of at least 2,659,849. Equation (5) instead gives at most 2√(4T ln(4π²T³/(3δ)))+2+δT, about 421,864. This is below the lower bound.

## Implications and limits

This contradicts (5) read over the algorithm’s stated parameter range. A guarantee intended only for the full radius needs that qualification. This example does not test αw=1, reject all asymptotic bounds or assess the experiments. T is a scalar in the formulas. No rounds are simulated.

## Page excerpts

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
