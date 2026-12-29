[Index](../index.en.md) · [中文](BiSMO.zh.md) · Tier 2

# BiSMO-RL reduces the two errors by about 31% and 33%, below the stated 45.6% and 50.1%

**Efficient Bilevel Source Mask Optimization**

Guojin Chen, Peng Xu, Hongquan He, Hao Geng, Bei Yu

[IEEE TCAD 45(9), September 2026](https://doi.org/10.1109/tcad.2025.3650385) · [Full text](../papers/BiSMO.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J184-TCAD2026-SMO.pdf) · [Python](../checks/BiSMO.py)

## Affiliation and source

Page 1 lists Guojin Chen at Huawei, Hong Kong. This is the IEEE journal copy hosted at CUHK.

## Where to look

PDF page 8 (4131), right column, item 2, and Table III(b–c) on page 9. The comparator is the best AM-SMO. Abbe-Abbe [6] has lower L2 and PVB than the other AM-SMO on all three datasets.

## Calculation

With [6] as baseline, mean L2 falls from 37861 to 25970, a reduction of 11891/37861 ≈ 31.4%. Mean PVB falls from 55635 to 37126, a reduction of 18509/55635 ≈ 33.3%. Averaging individual dataset reductions also fails to yield 45.6% and 50.1%. Reversing the question and measuring how much higher [6] is relative to RL gives about 45.8% and 49.9%, close to the stated values.

## Implications and limits

All three datasets favor RL. The discrepancy affects the magnitude of the reduction against the best comparator. The reversed denominator is a possible explanation only.

## Page excerpts

[p. 1](../papers/BiSMO.pdf#page=1)

![p. 1](../evidence/BiSMO-1-p1.png)

[p. 8](../papers/BiSMO.pdf#page=8)

![p. 8](../evidence/BiSMO-2-p8.png)

[p. 9](../papers/BiSMO.pdf#page=9)

![p. 9](../evidence/BiSMO-3-p9.png)

SHA-256 · `713e2e9ec1a915054d702defb8681e558e7ae59fc794f0bf1ebb2cda4fe943c3`
