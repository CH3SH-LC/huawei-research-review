[Index](../index.en.md) · [中文](GFA.zh.md) · Tier 3

# The transpose below Equation (7) makes the matrix product undefined

**Learning Graphical Models Under Low-Rank Factor Analysis Structure**

Rui Zhou, Jiaxi Ying, Wenqiang Pu, Licheng Zhao, Wenjie Wang

[ICASSP 2026](https://doi.org/10.1109/icassp55912.2026.11463936) · [Full text](../papers/GFA.pdf) · [Source PDF](https://ruihkust.github.io/_pages/papers/conferences/ICASSP2026-FAS.pdf) · [Python](../checks/GFA.py)

## Affiliation and source

On page 1 the double dagger for Wenjie Wang denotes Theory Lab, Central Research Institute, 2012 Labs, Huawei Technologies Co., Ltd. This IEEE Xplore copy hosted on an HKUST author page carries ICASSP 2026 pages 401–405.

## Where to look

Page 2 specifies r<p, U of size p by r, M̃ of size p by p and UᵀU=Iᵣ. The right column reduces (6) to r scalar problems in (7), defining bᵢ=[U M̃ Uᵀ]ᵢᵢ below it. Line 4 of Algorithm 2 on page 3 uses the scalar update.

## Calculation

Grouping from the left requires the r columns of U to match the p rows of M̃. Grouping from the right requires the p columns of M̃ to match the r rows of Uᵀ. Neither works, including for p=100 and r=5 in the synthetic experiment on page 3. Expanding the squared norm in (6) gives cross term −2 tr(Λ Uᵀ M̃ U), so the corresponding scalar is [Uᵀ M̃ U]ᵢᵢ from a 5-by-5 matrix.

## Implications and limits

Moving the transpose to the left U gives a dimensionally valid reduction of (6). This is a typesetting issue. It does not establish that the implementation used the wrong matrix or that the experiments are incorrect.

## Page excerpts

[p. 1](../papers/GFA.pdf#page=1)

![p. 1](../evidence/GFA-1-p1.png)

[p. 1](../papers/GFA.pdf#page=1)

![p. 1](../evidence/GFA-2-p1.png)

[p. 2](../papers/GFA.pdf#page=2)

![p. 2](../evidence/GFA-3-p2.png)

[p. 2](../papers/GFA.pdf#page=2)

![p. 2](../evidence/GFA-4-p2.png)

[p. 3](../papers/GFA.pdf#page=3)

![p. 3](../evidence/GFA-5-p3.png)

[p. 3](../papers/GFA.pdf#page=3)

![p. 3](../evidence/GFA-6-p3.png)

SHA-256 · `05b9f1859a1f2c831b6a7a7e95942174724b46ff605ce36fe039f0000766d686`
