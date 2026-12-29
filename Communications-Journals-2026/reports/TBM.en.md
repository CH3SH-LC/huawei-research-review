[Index](../index.en.md) · [中文](TBM.zh.md) · Tier 2

# Algorithm 2 overwrites messages already decoded in the same iteration

**Tensor-Based Modulation-Enabled Signaling for Massive Unsourced Random Access in Cell-Free Networks**

Ala Baccar, Sofiane Kharbech, Alexis Decurninge, Joumana Farah, Eric Pierre Simon

[IEEE Access 14 (2026)](https://doi.org/10.1109/access.2026.3731346) · [Full text](../papers/TBM.pdf) · [Source PDF](https://hal.science/hal-05746871/document) · [Python](../checks/TBM.py)

## Affiliation and source

In the IEEE copy with a HAL cover, PDF page 2 lists Ala Baccar, Sofiane Kharbech and Alexis Decurninge at Huawei France R&D.

## Where to look

See Equations (19–20) and Rₗ ≤ Kₐ in Section C on PDF page 8. Page 9 gives Algorithm 2, lines 3, 9, 13 and 14, the missed detection definition and the single-iteration setting. See the left plot in Figure 5 on page 10.

## Calculation

At the first iteration the previous set at each access point is empty. Suppose A and B pass the check in order. Line 13 first writes the union of the empty set with {A}, then the union of the empty set with {B}. Only B remains. If nothing passes, the current set also lacks initialization. Thus 12 access points can forward at most 12 messages in one iteration. With threshold 1 each accepted message needs at least two reports, leaving at most six messages. The experiment sets Rₗ=30, hence Kₐ is at least 30. For distinct active messages, the miss probability must be at least 1−6/30=0.80, versus 0.081 in Figure 5.

## Implications and limits

The two-message overwrite does not depend on a global uniqueness assumption. The numerical bound assumes distinct messages. Initializing the current set from the preceding set and adding each valid message to the current set would avoid this loss. The printed procedure alone cannot establish what the implementation did or invalidate the measurements.

## Page excerpts

[p. 2](../papers/TBM.pdf#page=2)

![p. 2](../evidence/TBM-1-p2.png)

[p. 8](../papers/TBM.pdf#page=8)

![p. 8](../evidence/TBM-2-p8.png)

[p. 8](../papers/TBM.pdf#page=8)

![p. 8](../evidence/TBM-3-p8.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-4-p9.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-5-p9.png)

[p. 9](../papers/TBM.pdf#page=9)

![p. 9](../evidence/TBM-6-p9.png)

[p. 10](../papers/TBM.pdf#page=10)

![p. 10](../evidence/TBM-7-p10.png)

SHA-256 · `16dfad020d6c412b23187c50ca3d9031263960ec8116cdde22c259d51b01744f`
