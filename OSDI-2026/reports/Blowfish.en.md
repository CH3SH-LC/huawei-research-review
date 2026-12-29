[Index](../index.en.md) · [中文](Blowfish.zh.md) · Tier 3

# The two latency reductions appear in reverse order against the stated single-page baseline

**Blowfish: Elastic Virtual Machine Memory for Disaggregated Memory**

Yulong Zhang, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Yilong Luo and Diyu Zhou, SCS, Peking University, China; Quan Chen, Shanghai Jiao Tong University; Quanxi Li, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Mosong Zhou, Lei Zhu, Senbo Fu, and Qian Peng, Huawei Cloud; Huimin Cui and Xiaobing Feng, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Tao Xie, SCS, Peking University, China; Chenxi Wang, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences

[OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/zhang-yulong) · [Full text](../papers/Blowfish.pdf) · [Published PDF](https://www.usenix.org/system/files/osdi26-zhang-yulong.pdf) · [Python](../checks/Blowfish.py)

## Affiliation and source

Page 1 lists Mosong Zhou, Lei Zhu, Senbo Fu and Qian Peng at Huawei Cloud.

## Where to look

Section 3.2.2 on pages 5–6 covers guest paging and gives HyperAlloc-4K times of 36 and 21 microseconds to reclaim and restore one 4 KB cold page. Page 10 defines -G as guest paging. Below Figure 11(a) on page 14, Blowfish times of 14.5 and 9.8 microseconds are described as 53% and 60% lower than HyperAlloc-4K-G, respectively. The abstract on page 2 and conclusion on page 15 give factors of 2.48 and 2.14 in reclaim and restore order.

## Calculation

Using those baselines gives 1−14.5/36≈59.72% for reclaim and 1−9.8/21≈53.33% for restore. Dividing old latency by new gives 2.48 and 2.14 to two decimal places, matching the abstract. Converting just those factors also gives reductions of about 60% and 53%, in that order.

## Implications and limits

The check concerns the ordering for the single-page comparison. A separate baseline on page 14 would need roughly 30.85 and 24.50 microseconds to give 53% and 60%, which cannot be reproduced from page 6. Both operations improve under either reading.

## Page excerpts

[p. 1](../papers/Blowfish.pdf#page=1)

![p. 1](../evidence/Blowfish-1-p1.png)

[p. 2](../papers/Blowfish.pdf#page=2)

![p. 2](../evidence/Blowfish-2-p2.png)

[p. 5](../papers/Blowfish.pdf#page=5)

![p. 5](../evidence/Blowfish-3-p5.png)

[p. 6](../papers/Blowfish.pdf#page=6)

![p. 6](../evidence/Blowfish-4-p6.png)

[p. 10](../papers/Blowfish.pdf#page=10)

![p. 10](../evidence/Blowfish-5-p10.png)

[p. 14](../papers/Blowfish.pdf#page=14)

![p. 14](../evidence/Blowfish-6-p14.png)

[p. 15](../papers/Blowfish.pdf#page=15)

![p. 15](../evidence/Blowfish-7-p15.png)

SHA-256 · `315c152e2a6ac438fd1351c437b50fb151e8f954fc91b0e40f97ea94a6bca992`
