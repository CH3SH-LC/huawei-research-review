# The same five methods have citation numbers one apart across the poster

**G²TR: Generation-Guided Visual Token Reduction for Separate-Encoder Unified Multimodal Models**  
NeurIPS 2026 poster · H00B5A5BD38E728 · Tier 3

[Original file](original.png) · [Conference source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/155624.png) · [check.py](check.py)

Zhixin Wang, Zhikai Chen and Renjing Pei carry marker 2 for Huawei Technologies Ltd. in the header.

## Evidence

Compare the table under Observations and Research Questions on the left with Main Result on the right. Both InternVL-U and BAGEL-7B use the same identifiers on the right.

| Method | Left | Right |
|---|---:|---:|
| FastV | 3 | 2 |
| W-FastV | 34 | 33 |
| PDrop | 40 | 39 |
| VSCAN | 42 | 41 |
| IVC-Prune | 28 | 27 |

Matching by method name shows that every left identifier exceeds its right counterpart by one. The tables do not specify separate numbering schemes.

The poster alone does not uniquely identify the five references. This check does not choose which column to retain or challenge the benchmark scores.

## Source excerpts

**Authors and affiliations** · pixel rectangle from top left (442, 0, 1768, 210)

![Authors and affiliations](view-1.png)

**Method table on the left** · pixel rectangle from top left (142, 716, 622, 862)

![Method table on the left](view-2.png)

**Main results on the right** · pixel rectangle from top left (1641, 528, 2123, 716)

![Main results on the right](view-3.png)

## Verification

The script uses Pillow to verify the file hash and compare each crop pixel for pixel. Check the manually transcribed entries against the crops before interpreting the calculations. No OCR is used.

```sh
python check.py
```

Original file SHA-256 `504ef69f2ac08e6b3037feca2a46bd0d2ff15c3e5c4f374a2d29d67fb6b1ede2`
