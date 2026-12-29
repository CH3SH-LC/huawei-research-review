[Index](../index.en.md) · [中文](CoreCapture.zh.md) · Tier 2

# The text swaps the F1 drops for removing the semantic and temporal streams

**CoreCapture: Anomaly-Aware System Trace Sampling for Resource-Constrained Mobile Devices**

Yongqian Sun, Xiaotian Wang, Yicheng Sui, Jintao Feng, Yue Zhang, Shenglin Zhang, Bowen Zheng, Qiang Li, Wei Liang, Dan Pei

[SIGOPS ATC 2026 · pp. 953–968](https://doi.org/10.1145/3828523.3857128) · [Full text](../papers/CoreCapture.pdf) · [Source PDF](https://nkcs.iops.ai/wp-content/uploads/2026/11/CoreCapture.pdf) · [Python](../checks/CoreCapture.py)

## Affiliation and source

Page 1 lists Bowen Zheng, Qiang Li and Wei Liang at Huawei. This SIGOPS ATC 2026 copy hosted by the Nankai University group carries proceedings pages 953–968.

## Where to look

The lower right of page 10 assigns a trace-level F1 drop of about 55%–61% to removing the semantic stream and 10%–12% to removing the temporal stream. Table 7 on page 11 names each single-stream variant by the modality retained.

## Calculation

Removing semantics leaves Temporal-only. Fling goes from 0.800 to 0.723 and Animation from 0.751 to 0.664, drops of 9.63% and 11.58%. Removing timing leaves Semantic-only, with scores of 0.362 and 0.294 and drops of 54.75% and 60.85%. Using the full score as denominator recovers both ranges in reverse order.

## Implications and limits

Under the row labels, removing timing has the larger effect. This changes the interpretation of the ablation. The full system still has the highest score in each scenario. The paper alone cannot establish whether the labels or prose need correction.

## Page excerpts

[p. 1](../papers/CoreCapture.pdf#page=1)

![p. 1](../evidence/CoreCapture-1-p1.png)

[p. 1](../papers/CoreCapture.pdf#page=1)

![p. 1](../evidence/CoreCapture-2-p1.png)

[p. 10](../papers/CoreCapture.pdf#page=10)

![p. 10](../evidence/CoreCapture-3-p10.png)

[p. 11](../papers/CoreCapture.pdf#page=11)

![p. 11](../evidence/CoreCapture-4-p11.png)

SHA-256 · `3fe128618f606947bd29e258e659d407784e9302b6623e19de32f7b8e9adfb11`
