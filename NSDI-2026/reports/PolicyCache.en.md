[Index](../index.en.md) · [中文](PolicyCache.zh.md) · Tier 2

# The convergence proof gives an empty steady-state interval for one flow

**PolicyCache: Intra-flow Learning in Congestion Control**

Han Tian, Han Wang, and Wenbo Li, University of Science and Technology of China; Xudong Liao, Decang Sun, and Wenxue Li, Hong Kong University of Science and Technology; Donghui Chen, Bin Huang, and Senbo Fu, Huawei Technologies Co., Ltd.; Junxue Zhang, University of Science and Technology of China; Dian Shen, Southeast University; Kai Chen, Hong Kong University of Science and Technology

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/shen) · [Full text](../papers/PolicyCache.pdf) · [Published PDF](https://www.usenix.org/system/files/nsdi26-tian.pdf) · [Python](../checks/PolicyCache.py)

## Affiliation and source

Page 1 lists Donghui Chen, Bin Huang and Senbo Fu at Huawei Technologies Co., Ltd.

## Where to look

Theorem 1 and Lemma 1 on pages 9–10 concern equal rates and no queuing. Appendix B on page 17 explicitly includes a single flow. Equation (9) on page 19 sets T=(b+1)C/(2b). The left column on page 20 requires C ≤ lim S < nT for the aggregate steady-state rate.

## Calculation

For positive capacity C, one flow and b>1 as in the lemma, nT/C=(b+1)/(2b)<1. At b=900 from page 20, the upper bound is about 0.50056C, below the lower bound C. The multi-flow argument also needs a distinction between strict and weak inequalities. Set C=1, rates to 0.9 and 0.7, b=900 and the step to 0.025. The rates are separated enough to prevent crossing in one step. Even with opposite probes, each same-direction group includes its own flow, so both sums exceed T. By (9), both flows have zero probability of increasing at this state.

## Implications and limits

The interval cannot cover the stated single-flow case. Nor must the faster flow have a strictly lower one-step probability of increasing. The second example allows a strict difference across multiple steps. These are gaps in the proof and do not establish long-run unfairness or invalidate measured performance.

## Page excerpts

[p. 1](../papers/PolicyCache.pdf#page=1)

![p. 1](../evidence/PolicyCache-1-p1.png)

[p. 9](../papers/PolicyCache.pdf#page=9)

![p. 9](../evidence/PolicyCache-2-p9.png)

[p. 10](../papers/PolicyCache.pdf#page=10)

![p. 10](../evidence/PolicyCache-3-p10.png)

[p. 17](../papers/PolicyCache.pdf#page=17)

![p. 17](../evidence/PolicyCache-4-p17.png)

[p. 18](../papers/PolicyCache.pdf#page=18)

![p. 18](../evidence/PolicyCache-5-p18.png)

[p. 19](../papers/PolicyCache.pdf#page=19)

![p. 19](../evidence/PolicyCache-6-p19.png)

[p. 20](../papers/PolicyCache.pdf#page=20)

![p. 20](../evidence/PolicyCache-7-p20.png)

SHA-256 · `dc7be35a21bedfcba120ca806a5ab473a3d1fad1e73d5588d52195ea29bb269c`
