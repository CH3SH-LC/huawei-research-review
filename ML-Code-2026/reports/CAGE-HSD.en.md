[Index](../index.en.md) · [中文](CAGE-HSD.zh.md) · Tier 2

# With the documented merged target sets, 3534 false alarms in Table IV give 4.66%

**From Contrastive to Generative Alignment: Large-Scale Hierarchical Multimodal Pretraining for Hotspot Detection**

Xinyun Zhang, Yuyang Chen, Yiwen Wu, Su Zheng, Ran Chen, Min Li, Hao Geng, Binwu Zhu, Mingxuan Yuan, Bei Yu

[IEEE TCAD 45(10), October 2026](https://doi.org/10.1109/tcad.2026.3660602) · [Full text](../papers/CAGE-HSD.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J192-TCAD2026-CAGE-HSD.pdf) · [Python](../checks/CAGE-HSD.py)

[Counts](https://github.com/yxgnahz/OpenHSDBench/blob/2886354292c85fb87d8d3f76e5d3276f531c7db1/README.md#L28-L35) · [Protocol](https://github.com/yxgnahz/OpenHSDBench/blob/2886354292c85fb87d8d3f76e5d3276f531c7db1/README.md#L103-L109) · [Offline excerpts](../sources/CAGE-HSD.json)

## Affiliation and source

Page 1 lists Ran Chen and Mingxuan Yuan at Huawei, Shenzhen. The IEEE copy is hosted by CUHK. The OpenHSDBench project linked on page 2 is pinned to commit 2886354292c85fb87d8d3f76e5d3276f531c7db1.

## Where to look

Equation (1) on page 3 divides false alarms by the evaluation set’s non-hotspot count. Table I on page 8 gives split sizes. Page 9 specifies training on Via-1 and testing on Via-2 through Via-4, with results in Table IV. README lines 108–109 direct the reader to merge training and test splits for each target.

## Calculation

The three non-hotspot counts under that protocol are 11231+7465, 18418+12483 and 13797+12445, totaling 75839. The ratio 3534/75839 is 4.66%, against 10.91% in the table. Even assigning every false alarm to the smallest target gives an unweighted mean of at most 3534/18696/3≈6.30%. Restricting the denominator to the 32393 test non-hotspots yields 3534/32393≈10.91%.

## Implications and limits

The discrepancy is between the article and the project’s reproduction protocol. A test-only denominator explains this particular percentage. That leaves the calculation used in the table and the actual training samples unresolved. Averaging repeated runs on the same fixed evaluation set would preserve the denominator.

## Page excerpts

[p. 1](../papers/CAGE-HSD.pdf#page=1)

![p. 1](../evidence/CAGE-HSD-1-p1.png)

[p. 2](../papers/CAGE-HSD.pdf#page=2)

![p. 2](../evidence/CAGE-HSD-2-p2.png)

[p. 3](../papers/CAGE-HSD.pdf#page=3)

![p. 3](../evidence/CAGE-HSD-3-p3.png)

[p. 8](../papers/CAGE-HSD.pdf#page=8)

![p. 8](../evidence/CAGE-HSD-4-p8.png)

[p. 9](../papers/CAGE-HSD.pdf#page=9)

![p. 9](../evidence/CAGE-HSD-5-p9.png)

[p. 9](../papers/CAGE-HSD.pdf#page=9)

![p. 9](../evidence/CAGE-HSD-6-p9.png)

SHA-256 · `27c5eab18fbc99c31baebd7104abfb95ebf847188002c864bf3ca5c1e24d81b8`
