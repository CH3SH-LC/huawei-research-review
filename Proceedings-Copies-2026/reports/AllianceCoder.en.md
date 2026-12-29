[Index](../index.en.md) · [中文](AllianceCoder.zh.md) · Tier 3

# Section 5.1 cites the wrong table for the preliminary experiment, with two readings of a CoderEval score

**What to Retrieve for Effective Retrieval-Augmented Code Generation? An Empirical Study and Beyond**

Wenchao Gu, Juntao Chen, Yanlin Wang, Tianyue Jiang, Xingzhe Li, Mingwei Liu, Xilin Liu, Yuchi Ma, Zibin Zheng

[ICSE 2026 · pp. 118–130](https://doi.org/10.1145/3744916.3773224) · [Full text](../papers/AllianceCoder.pdf) · [Source PDF](https://mediatum.ub.tum.de/doc/1873779/document.pdf) · [Python](../checks/AllianceCoder.py)

[同题版本 / Related version · arXiv:2503.20589v1](https://arxiv.org/abs/2503.20589v1)

## Affiliation and source

Page 1 lists Xilin Liu and Yuchi Ma at Huawei Cloud Computing Technologies Co., Ltd. This ICSE 2026 copy hosted by the Technical University of Munich carries proceedings pages 118–130. The related arXiv:2503.20589v1 is not counted separately.

## Where to look

Section 5.1 on page 5 cites Table 7 for the preliminary comparison of retrieved information. Table 7 on page 8 groups cases by API containment and reports CPass and BPass. Table 2 on page 4 is the comparison of information combinations using Pass@1, Pass@3 and Pass@5.

## Calculation

Also compare Tables 2, 4 and 8 on pages 4, 5 and 10. The GPT combination of context and API has the same three RepoExec scores of 37.75, 44.51 and 47.04 and the same first two CoderEval scores of 36.52 and 41.30. The last Pass@5 is 41.47 in the first two tables and 41.74 in Table 8, a difference of 0.27 percentage point. Pages 4 and 9 of the preprint also show these two readings.

## Implications and limits

The confirmed issue is the cross-reference. Page 11 mentions repeated experiments and averaging. It is unclear whether the tables reuse one aggregate, so the score difference is a check for readers and does not establish which value is wrong. Both exceed AllianceCoder’s 41.30 in Table 8.

## Page excerpts

[p. 1](../papers/AllianceCoder.pdf#page=1)

![p. 1](../evidence/AllianceCoder-1-p1.png)

[p. 1](../papers/AllianceCoder.pdf#page=1)

![p. 1](../evidence/AllianceCoder-2-p1.png)

[p. 4](../papers/AllianceCoder.pdf#page=4)

![p. 4](../evidence/AllianceCoder-3-p4.png)

[p. 5](../papers/AllianceCoder.pdf#page=5)

![p. 5](../evidence/AllianceCoder-4-p5.png)

[p. 8](../papers/AllianceCoder.pdf#page=8)

![p. 8](../evidence/AllianceCoder-5-p8.png)

[p. 10](../papers/AllianceCoder.pdf#page=10)

![p. 10](../evidence/AllianceCoder-6-p10.png)

[p. 11](../papers/AllianceCoder.pdf#page=11)

![p. 11](../evidence/AllianceCoder-7-p11.png)

SHA-256 · `200fb68b41e918b3b16d82b84950a3442c1f1a2c3e214d39764be99450f762fe`
