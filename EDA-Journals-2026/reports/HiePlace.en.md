[Index](../index.en.md) · [中文](HiePlace.zh.md) · Tier 2

# On ten comparable boards total cost rises by 4%, against a reported 18% drop

**HiePlace: Efficient Hierarchical PCB Placement**

Shanyi Li, Zhen Zhuang, Mingyu Liu, Weihua Sheng, Bei Yu, Tsung-Yi Ho

[IEEE TCAD 45(1), January 2026](https://doi.org/10.1109/tcad.2025.3580511) · [Full text](../papers/HiePlace.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J156-TCAD2026-HiePlace.pdf) · [Python](../checks/HiePlace.py)

## Affiliation and source

Page 1 lists Mingyu Liu at Huawei Cloud and Weihua Sheng at Huawei HiSilicon. The IEEE copy hosted at CUHK appeared online in 2025 and in the January 2026 issue.

## Where to look

See Table II on PDF page 10 (journal page 437), especially Cost, Ratio and the discussion in the left column. Method [25] has N/A for PCB11 through PCB15.

## Calculation

For PCB1 through PCB10, HiePlace totals 148558 versus 142844 for [25], a 4.00% increase. Averaging percentage changes relative to [25] across boards gives a 14.91% increase. PCB10 alone rises from 6495 to 18723, a difference of 12228 that exceeds the net increase. Subtracting the printed ratios 0.52 and 0.34 gives 0.18. Even with a common denominator, a relative decrease would require division by 0.52.

## Implications and limits

Neither comparison on matched boards supports the reported 18% reduction. HiePlace does cost less on eight of the ten boards and solves five more. The separate 66% reduction in total cost against [29] plus manual work is reproducible across all fifteen boards.

## Page excerpts

[p. 1](../papers/HiePlace.pdf#page=1)

![p. 1](../evidence/HiePlace-1-p1.png)

[p. 10](../papers/HiePlace.pdf#page=10)

![p. 10](../evidence/HiePlace-2-p10.png)

[p. 10](../papers/HiePlace.pdf#page=10)

![p. 10](../evidence/HiePlace-3-p10.png)

SHA-256 · `09c69ab282df6fca087a76026a19ab330fdf21d87593152cde4af133ba2588bc`
