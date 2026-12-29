[Index](../index.en.md) · [中文](GUIGroup.zh.md) · Tier 2

# Three ablations fall below the strongest baseline while the full model still leads

**GUIGroup: Enabling Functional Layout Grouping With Multimodal Large Language Models**

Yulei Zhang, Yifan Yang, Zejun Zhang, Xiaoqian Li, Kui Liu, Zhenchang Xing, Xin Xia, Lingfeng Bao

[IEEE TSE 52(6), 1944–1959 (2026) · author copy](https://doi.org/10.1109/tse.2026.3688725) · [Full text](../papers/GUIGroup.pdf) · [Source PDF](https://baolingfeng.github.io/papers/TSE_GUIGroup.pdf) · [Python](../checks/GUIGroup.py)

[Crossref](https://api.crossref.org/works/10.1109/tse.2026.3688725)

## Affiliation and source

Page 1 lists Kui Liu at Huawei. The author-hosted PDF has a LaTeX template header. Its date cannot establish publication, and the journal text has not been checked for this discrepancy.

## Where to look

Compare the abstract, the Total group in Table I on page 7, Table II on page 9 and item 3 on page 10. Both tables cover IoU 0.5 to 0.9.

## Calculation

Of eight baselines, GUI-G² scores 0.4802 on F1, ahead of CoT at 0.4752. The full model scores 0.5353, a gain of 11.47% over the former and 12.65% over the latter. The −f, −d and −fr variants score 0.3577, 0.3804 and 0.3474. Only −r at 0.5316 beats 0.4802. Page 10 says every variant beats the strongest baseline and uses 0.3046, the Psychologically-Inspired entry. Even against that comparator, 0.3474 represents a 14.05% gain compared with the stated 10.43%.

## Implications and limits

This changes the comparison for the reduced variants. The full model still has the highest overall F1 in Table I. These are comparisons of point estimates only, without a test of statistical significance.

## Page excerpts

[p. 1](../papers/GUIGroup.pdf#page=1)

![p. 1](../evidence/GUIGroup-1-p1.png)

[p. 1](../papers/GUIGroup.pdf#page=1)

![p. 1](../evidence/GUIGroup-2-p1.png)

[p. 7](../papers/GUIGroup.pdf#page=7)

![p. 7](../evidence/GUIGroup-3-p7.png)

[p. 9](../papers/GUIGroup.pdf#page=9)

![p. 9](../evidence/GUIGroup-4-p9.png)

[p. 10](../papers/GUIGroup.pdf#page=10)

![p. 10](../evidence/GUIGroup-5-p10.png)

SHA-256 · `9f8fcf14cf76360e5340410234d83e7a281bc73e7662c600d69dd680f2548d05`
