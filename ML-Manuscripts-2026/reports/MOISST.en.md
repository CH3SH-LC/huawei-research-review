[Index](../index.en.md) · [中文](MOISST.zh.md) · Tier 2

# Two PandaSet tables give different full-method scores and reverse all three comparisons

**Refining Ground Truth Poses in Autonomous Driving Datasets via Neural Rendering**

Quentin Herau, Nathan Piasco, Moussab Bennehar, Luis Roldao, Dzmitry Tsishkou, Bingbing Liu, Cyrille Migniot, Pascal Vasseur, Cedric Demonceaux

[IEEE RA-L 11(11), 2026 · HAL accepted preprint](https://doi.org/10.1109/lra.2026.3732898) · [Full text](../papers/MOISST.pdf) · [Source PDF](https://u-picardie.hal.science/hal-05749195/document) · [Python](../checks/MOISST.py)

[Crossref](https://api.crossref.org/works/10.1109/lra.2026.3732898)

## Affiliation and source

Page 2 after the HAL cover lists Quentin Herau, Nathan Piasco, Moussab Bennehar, Luis Roldão, Dzmitry Tsishkou and Bingbing Liu at Huawei Noah’s Ark Lab. This review concerns the accepted copy marked PREPRINT VERSION.

## Where to look

PDF page 5 specifies ten PandaSet sequences. Page 6 reports a lead across novel-view synthesis metrics. Table III(b) on page 7 and Table IV on page 8 both specify NeRF-LS. Table IV(b) identifies its third row as the default full configuration.

## Calculation

In PSNR, SSIM and LPIPS order, the original pose scores are 22.08, 0.788 and 0.482 in both III(b) and IV(a). SOAC++ scores 22.32, 0.800 and 0.441. The main table gives MOISST++ 22.36, 0.803 and 0.433. Higher is better on the first two and lower on the last, so it leads on all three. The default full row in IV(b) gives 22.15, 0.796 and 0.471, behind that same SOAC++ comparator on all three. Even the separate-extrinsics row at 22.25, 0.799 and 0.465 trails on all three.

## Implications and limits

Both sets of full-method scores improve on the original poses. The lead over SOAC++ depends on which row is used. Independent training runs or seeds could yield different scores. This cross-table comparison is not a new experiment and does not establish which values to replace.

## Page excerpts

[p. 2](../papers/MOISST.pdf#page=2)

![p. 2](../evidence/MOISST-1-p2.png)

[p. 5](../papers/MOISST.pdf#page=5)

![p. 5](../evidence/MOISST-2-p5.png)

[p. 6](../papers/MOISST.pdf#page=6)

![p. 6](../evidence/MOISST-3-p6.png)

[p. 7](../papers/MOISST.pdf#page=7)

![p. 7](../evidence/MOISST-4-p7.png)

[p. 8](../papers/MOISST.pdf#page=8)

![p. 8](../evidence/MOISST-5-p8.png)

SHA-256 · `d018847cc42b760c7e59c3301802c76f2cf15db50f5de40e67b629651b2551c4`
