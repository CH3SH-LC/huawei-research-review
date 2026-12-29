[Index](../index.en.md) · [中文](SSDO.zh.md) · Tier 2

# Algorithm 3 can miss the optimal split when two paths share a link

**A Fast Solver-Free Algorithm for Traffic Engineering in Large-Scale Data Center Network**

Yingming Mao, Xi'an Jiaotong University and Shanghai Innovation Institute; Qiaozhu Zhai, Xi'an Jiaotong University; Ximeng Liu, Shanghai Jiao Tong University; Zhen Yao and Xia Zhu, Huawei; Yuzhou Zhou, Xi'an Jiaotong University

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/mao) · [Full text](../papers/SSDO.pdf) · [Published PDF](https://www.usenix.org/system/files/nsdi26-mao.pdf) · [Python](../checks/SSDO.py)

## Affiliation and source

Page 1 lists Zhen Yao and Xia Zhu at Huawei.

## Where to look

Page 9 directs paths of three hops or more to the path formulation. Equation (11) in Appendix A on page 17 sums all traffic on a link. Algorithm 3 on page 18 promises optimal split ratios but assigns the same residual R[e] separately for each path.

## Calculation

One source–destination pair sends one unit over two three-hop paths. They share a first link of capacity 4. Each of the two remaining links has capacity 1 on the first path and 4 on the second. With fraction x on the first, the maximum utilization is max(1/4, x, (1−x)/4). Taking x=1/4 attains the shared-link lower bound of 1/4. Starting from an even split, each assignment subtracts just 1/8 from the shared utilization of 1/4. This leaves R[e]=1/8 and all private residuals zero. Near trial value u=0.30 the two caps are u and 4u−1/2, summing to 1 at 0.30. After bisection and normalization the first path carries about 0.30, giving an actual maximum utilization of about 0.30, roughly 20% above the attainable 0.25.

## Implications and limits

This reads the final Pij as the current pair's candidate set and uses an admissible equal initialization. Both assignments on the shared link give the same value in either order. The example concerns the printed path subproblem only. It does not assess the implementation, disjoint two-hop paths or overall experimental results.

## Page excerpts

[p. 1](../papers/SSDO.pdf#page=1)

![p. 1](../evidence/SSDO-1-p1.png)

[p. 9](../papers/SSDO.pdf#page=9)

![p. 9](../evidence/SSDO-2-p9.png)

[p. 17](../papers/SSDO.pdf#page=17)

![p. 17](../evidence/SSDO-3-p17.png)

[p. 17](../papers/SSDO.pdf#page=17)

![p. 17](../evidence/SSDO-4-p17.png)

[p. 18](../papers/SSDO.pdf#page=18)

![p. 18](../evidence/SSDO-5-p18.png)

SHA-256 · `2e15ea55c21e72508177d758dffef047c49bf23e88297cb1c80a374dbdcc679a`
