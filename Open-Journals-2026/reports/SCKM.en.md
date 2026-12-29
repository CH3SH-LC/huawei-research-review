[Index](../index.en.md) · [中文](SCKM.zh.md) · Tier 2

# Equation (16) is unnormalized, (17) is not equivalent, and Table 3 reverses the ranking rule

**SCKM: Symmetric Co-Skew Moment for User Selection in Federated Learning**

Liangyan Li, Yangyi Liu, Yimo Ning, Stefano Rini, Jun Chen

[Entropy 28(6), 630 (2026)](https://doi.org/10.3390/e28060630) · [Full text](../papers/SCKM.pdf) · [Source PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13298477.1/PMC13298477.1.pdf) · [Python](../checks/SCKM.py)

[PMC13298477](https://pmc.ncbi.nlm.nih.gov/articles/PMC13298477/)

## Affiliation and source

Affiliation 1 for Liangyan Li on page 1 is Huawei Technologies Co., Ltd., Waterloo. The copy is the Entropy edition in the PubMed Central open archive. Page numbers refer to the PDF.

## Where to look

Section 9 on page 17 specifies the scales σ₁ and σ₂ and coupling parameter ρ. It presents (16) as a joint density and (17) as its expansion. Page 18 says that ρ=0 gives the product of the independent marginal densities. Also compare section 4 on page 6, Table 3 on page 7 and the text below (6) on page 8.

## Calculation

**Total mass.** Set σ₁=σ₂=1 and ρ=0. Equation (16) becomes C exp(−|g₁|³−|g₂|³), with C=4Γ(2/3)/(3^(2/3)π). Substituting u=x³ on the positive half-line and using symmetry gives an integral of 2Γ(1/3)/3 for exp(−|x|³) over the real line. The joint integral is therefore C[2Γ(1/3)/3]²≈2.6438, greater than one. Independently of the constant, doubling both scales at zero coupling quadruples the integral while the prefactor stays fixed.

**Expansion.** Keep unit scales and zero coupling. At (−1,0) the exponent in (16) is −1. The signed cubes in (17) give +1. Even at positive coordinates (1,1) with ρ=1/2, the quantity negated in (16) is 2×1.5³=6.75, whereas (17) gives 2×(1+0.5³)+3×0.5×2=5.25. Adjusting a normalization constant alone cannot reconcile them.

**Ranking.** Page 6 says lower is better and the text below (6) specifies that rank 1 is best. Table 3 says higher is better. In the All average row the minimum is squared distance d₂² at 1.72. The maximum is cos₁ at 8.05. SCKM is 7.03. This concerns ranks in Table 3. Page 8 separately defines relative accuracy as a score to maximize.

## Implications and limits

Section 9 uses the distribution to motivate third moments and acknowledges the limits of the theory. The formulas as printed do not support that probabilistic interpretation. The opposing ranking rules change how Table 3 is read. These findings do not directly refute measured client-selection performance.

## Page excerpts

[p. 1](../papers/SCKM.pdf#page=1)

![p. 1](../evidence/SCKM-1-p1.png)

[p. 6](../papers/SCKM.pdf#page=6)

![p. 6](../evidence/SCKM-2-p6.png)

[p. 7](../papers/SCKM.pdf#page=7)

![p. 7](../evidence/SCKM-3-p7.png)

[p. 8](../papers/SCKM.pdf#page=8)

![p. 8](../evidence/SCKM-4-p8.png)

[p. 17](../papers/SCKM.pdf#page=17)

![p. 17](../evidence/SCKM-5-p17.png)

[p. 18](../papers/SCKM.pdf#page=18)

![p. 18](../evidence/SCKM-6-p18.png)

SHA-256 · `572bfb41393b1915aa6f544b71e7cd7a7a79129fda80b5521f9946157fe660c8`
