# Slide 6 labels depth estimation as camera pose estimation

**TurboVGGT: Fast Visual Geometry Reconstruction with Adaptive Alternating Attention**  
NeurIPS 2026 slides · H6A25693451891C · Tier 3

[Original file](original.pdf) · [Conference source](https://neurips.cc/media/neurips-2026/Slides/151960.pdf) · [check.py](check.py)

On slide 1 David Huang, Guile Wu, Chengjie Huang and Dongfeng Bai carry marker 1 for Huawei Noah’s Ark Lab. Bingbing Liu has marker 3 for the Foundation Model Department at Huawei.

## Evidence

Both the upper-right and lower-left tables on slide 6 of 8 are captioned camera pose estimation. The third dataset is Sintel on the upper right and RealEstate10K on the lower left.

The upper-right table reports AbsRel and δ<1.25. The TurboVGGT pairs on 7-Scenes, N-RGBD and Sintel are (0.296, 0.980), (0.013, 0.994) and (0.287, 0.650), respectively.

Table 3 on page 8 of author version 2605.14315v2 labels these as depth estimation. The three datasets, metrics and all six values match. The lower-left pose table on slide 6 uses RRA, RTA and AUC.

Following the upper-right caption would misidentify depth results as pose results. The finding is confined to this slide caption. The author manuscript supplies the comparison.

## Source excerpts

**Slide 1 affiliations** · page and rectangle in points (1, 18, 157, 947, 351)

![Slide 1 affiliations](view-1.png)

**Slide 6 upper right** · page and rectangle in points (6, 570, 77, 949, 220)

![Slide 6 upper right](view-2.png)

**Slide 6 lower left** · page and rectangle in points (6, 5, 366, 591, 502)

![Slide 6 lower left](view-3.png)

**Author version page 8, Table 3** · page and rectangle in points (8, 123, 187, 490, 280)

![Author version page 8, Table 3](view-4.png)

## Verification

[Comparison PDF](reference.pdf) · [arXiv 2605.14315v2](https://arxiv.org/pdf/2605.14315v2)  
SHA-256 `15abf1a47b6075bc817062fa4000c5f8489a90267f1bde471c77aaae9501403b`

With PyMuPDF, the script checks both file hashes, the slide captions and the text of Table 3 in the author manuscript. The table cells on slide 6 are images and require a visual comparison.

```sh
python check.py
```

Original file SHA-256 `0271ca37954c21e158398fc96a0a0543b799df15e80703ecccc422b8d83a6611`
