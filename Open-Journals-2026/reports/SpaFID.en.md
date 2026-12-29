[Index](../index.en.md) · [中文](SpaFID.zh.md) · Tier 2

# A drop from 40% to 20% for DP3 is described as 50 percentage points

**SpaFID: Predictive Inverse Dynamics for 3D-Aware Robotic Manipulation with Spatial Foresight**

Cui Miao, Zhisheng Lv, Jingyuan Sun, Yongfu Zha, Jie Peng, Xiaodong Wang

[Machines 14(12), 1395 (2026)](https://doi.org/10.3390/machines14121395) · [Full text](../papers/SpaFID.pdf) · [Source PDF](https://mdpi-res.com/d_attachment/machines/machines-14-01395/article_deploy/machines-14-01395.pdf) · [Python](../checks/SpaFID.py)

## Affiliation and source

Affiliation 2 for Jingyuan Sun on page 1 is Huawei Technologies, Beijing. This check uses the Machines journal PDF from the MDPI resource archive.

## Where to look

The opening paragraph on page 18 compares success-rate drops under object changes as 11 points for SpaFID, 18 for Lift3D and 50 for DP3. The left panel of Figure 8 labels DP3 with −50%. On the same page, Table 11 specifies percentage-point changes in parentheses and gives both original and perturbed rates.

## Calculation

From the Original and Object rows, DP3 falls from 40% to 20%, a difference of 20 percentage points. The 50% relative decrease comes from (40−20)/40. Lift3D falls from 90% to 72%, a drop of 18 percentage points or 20% in relative terms. SpaFID falls from 100% to 89%, a drop of 11 percentage points or 11% in relative terms.

Figure 8 labels DP3 with −50%, consistent with the relative change, and Lift3D with −18%, numerically matching the point difference. The prose treats these quantities as having the same unit. All three parenthetical entries in Table 11, −20, −18 and −11, agree with the percentage-point calculation.

## Implications and limits

On a common scale, DP3’s drop exceeds SpaFID’s by 9 percentage points. The figures in the prose imply 39 points. This affects the size of the gap while preserving the order of the three methods for this particular disturbance.

## Page excerpts

[p. 1](../papers/SpaFID.pdf#page=1)

![p. 1](../evidence/SpaFID-1-p1.png)

[p. 18](../papers/SpaFID.pdf#page=18)

![p. 18](../evidence/SpaFID-2-p18.png)

SHA-256 · `df840a4c3e35aba046de398a32d399a3943e2d367cae913d2257b59a8820b53e`
