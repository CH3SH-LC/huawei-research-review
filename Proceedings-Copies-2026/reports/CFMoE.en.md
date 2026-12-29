[Index](../index.en.md) · [中文](CFMoE.zh.md) · Tier 2

# Three score differences and one cache metric difference in Table 3 disagree with their inputs

**CFMoE: Cache-Friendly Mixture of Experts Model Serving System on Edge Devices**

Haoyu Zhang, Hongyi Wang, Jianwei Zheng, Yu Li, Tianyang Jiang, Zhenhua Li, Ning Jia

[MobiCom 2026 · pp. 780–795](https://doi.org/10.1145/3795866.3844455) · [Full text](../papers/CFMoE.pdf) · [Source PDF](https://www.thucloud.com/zhenhua/papers/[MobiCom'26]%20Cache%20Friendly%20MoE.pdf) · [Python](../checks/CFMoE.py)

## Affiliation and source

Page 1 associates Jianwei Zheng, Yu Li, Tianyang Jiang and Ning Jia, among others, with Huawei Technologies Co., Ltd. This MobiCom 2026 copy hosted by the Tsinghua University group carries proceedings pages 780–795.

## Where to look

The caption of Table 3 on page 13 compares model scores with LoD and ECR with the shared baseline. The right column on page 10 also states an ECR gain range of 0.011 to 0.266.

## Calculation

The model differences are 0.198−0.186=0.012 on Alpaca, 0.145−0.128=0.017 on WikiText and 0.186−0.198=−0.012 on SAMSum. The reported gains are 0.007, 0.011 and −0.007, respectively. SAMSum ECR gives 0.510−0.497=0.013 against 0.011. Rounding each input and the difference to three decimal places can account for at most 0.0015, less than each discrepancy.

## Implications and limits

The directions of the three score changes remain intact. The ECR differences computed across all twelve rows average 0.11717, consistent with 0.117 in the text. The discrepancies affect individual gains and the lower end of the range.

## Page excerpts

[p. 1](../papers/CFMoE.pdf#page=1)

![p. 1](../evidence/CFMoE-1-p1.png)

[p. 1](../papers/CFMoE.pdf#page=1)

![p. 1](../evidence/CFMoE-2-p1.png)

[p. 10](../papers/CFMoE.pdf#page=10)

![p. 10](../evidence/CFMoE-3-p10.png)

[p. 13](../papers/CFMoE.pdf#page=13)

![p. 13](../evidence/CFMoE-4-p13.png)

SHA-256 · `45d039423b316956b554aad4b6eecaf42fd208c1db36eec9da55d9235c977b07`
