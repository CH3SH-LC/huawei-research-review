[Index](../index.en.md) · [中文](Tensor.zh.md) · Tier 2

# Three independent sums in Equation (13) produce at most a rank-one tensor

**Tensor Decompositions for Signal Processing: Theory, Advances, and Applications**

Neriman Tokcan, Shakir Showkat Sofi, Van Tien Pham, Clémence Prévost, Sofiane Kharbech, Baptiste Magnier, Thanh Phuong Nguyen, Yassine Zniyed, Lieven de Lathauwer

[Signal Processing 238, 110191 (2026) · HAL v2 (2025)](https://doi.org/10.1016/j.sigpro.2025.110191) · [Full text](../papers/Tensor.pdf) · [Source PDF](https://hal.science/hal-05135784/document) · [Python](../checks/Tensor.py)

## Affiliation and source

PDF page 2 of HAL v2 dated 20 July 2025 identifies Sofiane Kharbech with Huawei France R&D through affiliation g. The cover lists the 2026 journal record. This review concerns the earlier manuscript.

## Where to look

Equation (6) on page 8 shares a column index across factors in CP decomposition. Equation (7) on page 9 supplies a core coefficient for each combination of indices. Equation (13) in Section 2.3 on page 15 discusses hyperspectral super-resolution and is followed by a discussion of coupled CP methods.

## Calculation

Indices i, j and k independently traverse the factor columns in (13) with no core coefficient. Distributivity factors the triple sum into one outer product of column sums. Its rank is at most one. Taking all factors A, B and E to be the two-dimensional identity yields ones at all eight entries. Using unit weights in (6), or a unit superdiagonal core in (7), gives ones only at (1,1,1) and (2,2,2).

## Implications and limits

The triple sum cannot describe the multicomponent CP model discussed nearby. Reading I on the right as an all-ones core could preserve the equality but would retain the rank restriction. This checks the survey expression alone and makes no claim about the implementations it cites.

## Page excerpts

[p. 2](../papers/Tensor.pdf#page=2)

![p. 2](../evidence/Tensor-1-p2.png)

[p. 8](../papers/Tensor.pdf#page=8)

![p. 8](../evidence/Tensor-2-p8.png)

[p. 9](../papers/Tensor.pdf#page=9)

![p. 9](../evidence/Tensor-3-p9.png)

[p. 15](../papers/Tensor.pdf#page=15)

![p. 15](../evidence/Tensor-4-p15.png)

SHA-256 · `efa7470335b03953cc1b66bdac15d1cdb42c8441b1379889a18ef119c32d41af`
