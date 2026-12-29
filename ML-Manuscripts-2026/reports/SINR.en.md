[Index](../index.en.md) · [中文](SINR.zh.md) · Tier 2

# The Gaussian sum can exceed one and need not be binary

**Reconstruction of SINR Maps From Sparse Measurements Using Group Equivariant Non-Expansive Operators**

Lorenzo Mario Amorosa, Francesco Conti, Nicola Quercioli, Flavio Zabini, Tayebeh Lotfi Mahyari, Yiqun Ge, Patrizio Frosini

[IEEE TMLCN 4 (2026) · HAL preprint](https://doi.org/10.1109/tmlcn.2026.3716686) · [Full text](../papers/SINR.pdf) · [Source PDF](https://hal.science/hal-05456540/document) · [Python](../checks/SINR.py)

[Crossref](https://api.crossref.org/works/10.1109/tmlcn.2026.3716686)

## Affiliation and source

Affiliation 3 on PDF page 2 of hal-05456540v1 lists Tayebeh Lotfi Mahyari and Yiqun Ge at Huawei Technologies Canada. The linked journal DOI identifies the corresponding article.

## Where to look

Equation (4) on PDF page 7 assigns the continuous reliability function range [0,1]. The text describes an approximate pixel implementation. Below Figure 4 on page 8, constant input reliability one is said to give only zero or one after sampling.

## Calculation

Take two samples at (0,0) and (σ,0), both with reliability one and any positive σ. At the first sample Equation (4) gives 1 + exp(−1/2) ≈ 1.60653. Even for fixed distinct samples the second contribution is positive at any finite separation. With just one sample, an unsampled point at distance σ has value exp(−1/2) ≈ 0.60653 rather than zero.

## Implications and limits

Small σ can make the tails negligible at well-separated locations. It cannot turn a continuous Gaussian sum into an exact binary indicator. A separately specified binary pixel mask could satisfy the requirement. The example identifies a missing step in the continuous formulation and makes no finding about reconstruction performance.

## Page excerpts

[p. 2](../papers/SINR.pdf#page=2)

![p. 2](../evidence/SINR-1-p2.png)

[p. 7](../papers/SINR.pdf#page=7)

![p. 7](../evidence/SINR-2-p7.png)

[p. 8](../papers/SINR.pdf#page=8)

![p. 8](../evidence/SINR-3-p8.png)

SHA-256 · `8bf05c0655b4dbe966053ec1937aa05d0e8d2abc63c2776b59f005fc59d6c5d9`
