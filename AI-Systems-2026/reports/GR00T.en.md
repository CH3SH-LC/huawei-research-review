[Index](../index.en.md) · [中文](GR00T.zh.md) · Tier 3

# The GR00T N1 input dimensions differ from NVIDIA’s model card

**Physical Artificial Intelligence in Consumer Electronics**

Haiwei Dong, Jun Yang

[IEEE Consumer Electronics Magazine 15(1), 2026 · HAL v2](https://doi.org/10.1109/mce.2025.3588306) · [Full text](../papers/GR00T.pdf) · [Source PDF](https://hal.science/hal-05249068/document) · [Python](../checks/GR00T.py)

[NVIDIA GR00T-N1-2B · input format](https://huggingface.co/nvidia/GR00T-N1-2B/blob/fc879581ca32f4f6d6e02cf0cc80452f6b0c3873/README.md#L70)

## Affiliation and source

PDF page 2 of hal-05249068v2 lists Haiwei Dong at the University of Ottawa and Huawei Canada. This check concerns the example in that copy.

## Where to look

The lower left of PDF page 4 describes the two-billion-parameter GR00T N1. The right column lists reference [5]. Line 70 of the pinned NVIDIA GR00T-N1-2B model card specifies the visual input.

## Calculation

The manuscript gives a 256 by 256 RGB input. The model card specifies 224 by 224. Those frames have 65536 and 50176 pixels respectively, a difference of 15360 before counting channels.

## Implications and limits

A camera frame may be resized during preprocessing. If 256 refers to an earlier stage that distinction needs to be made explicit. This check concerns input shape only and makes no inference about runtime memory or deployment performance.

## Page excerpts

[p. 2](../papers/GR00T.pdf#page=2)

![p. 2](../evidence/GR00T-1-p2.png)

[p. 4](../papers/GR00T.pdf#page=4)

![p. 4](../evidence/GR00T-2-p4.png)

[p. 4](../papers/GR00T.pdf#page=4)

![p. 4](../evidence/GR00T-3-p4.png)

SHA-256 · `b2391264940eb450213b0d00c798ac6b35f7f66dd9f0e30f8b11465d688d24fc`
