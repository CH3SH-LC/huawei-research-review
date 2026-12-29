[Index](../index.en.md) · [中文](RankTuner.zh.md) · Tier 2

# All 36 joint gains in Tables II and III differ from the printed products

**RankTuner: When Design Tool Parameter Tuning Meets Preference Bayesian Optimization**

Peng Xu, Su Zheng, Yuyang Ye, Chen Bai, Siyuan Xu, Hao Geng, Tsung-Yi Ho, Bei Yu

[IEEE TCAD 45(7), July 2026](https://doi.org/10.1109/tcad.2025.3628787) · [Full text](../papers/RankTuner.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J181-TCAD2026-RankTuner.pdf) · [Python](../checks/RankTuner.py)

## Affiliation and source

Page 1 lists Siyuan Xu at Huawei Noah’s Ark Lab. This is the IEEE journal copy hosted at CUHK.

## Where to look

PDF page 10 (3206), Tables II and III and the Evaluation Metrics formulas below them. With the same best and ref values, MPPI equals MPI1 times MPI2, while MPAI equals MPI1 times MAI.

## Calculation

For REMOTune on Rocket, multiplying 16.11% by −1.31% yields −0.211% for MPAI. Table III gives 15.01%. For Ours, 12.99% times 0.91% gives about 0.118% against a printed 6.68%. Direct substitution places Ours above REMOTune and first among all nine methods on this metric. Even allowing half a unit in the last decimal place for each input and output, both products disagree in every column across the two tables.

## Implications and limits

Optimizing a separate joint objective at a single design point, aggregating per-run products, or comparing changes in the product of performance and area would require additional definitions and inputs. The ranking here applies only to direct substitution of the named quantities. The separate hypervolume metric is unaffected.

## Page excerpts

[p. 1](../papers/RankTuner.pdf#page=1)

![p. 1](../evidence/RankTuner-1-p1.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-2-p10.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-3-p10.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-4-p10.png)

SHA-256 · `3ba62852b0e48cbb00be2d592c823e1f4324c88098adcd2ceb635317f090227b`
