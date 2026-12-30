# Two low SIRL macro averages change the margin over the 32B baseline

**PEARL: Solver-in-the-Loop Interactive Optimization Modeling from Natural Language**  
NeurIPS 2026 poster · H75A57A94DC4809 · Tier 2

[Original file](original.png) · [Conference source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152032.png) · [check.py](check.py)

Yuan Lan and Fan Zhang carry marker 3 for Huawei Technologies Co., Ltd. in the poster header.

## Evidence

Use the eight columns from NL4Opt through Resocratic in the upper-right Experiments & findings table. Read the estimates before ± and exclude Micro Avg.

The SIRL-Qwen2.5-7B entries give 355.92 ÷ 8 = 44.49 against 36.81 printed. The 32B entries give 548.20 ÷ 8 = 68.525 against 60.07. All 12 other row means are within 0.01 of their reported macro averages. PEARL reproduces at 69.71. Its margin over 32B falls from 9.64 to 1.185 points using the displayed components.

Shared nonnegative weights summing to one cannot account for these figures. Subtract the row’s Macro Avg from each cell in units of 0.01. Rounding the cells and average by half a unit each allows a weighted residual of at most one unit in absolute value.

- Take three times the SIRL 7B residuals, subtract twice Qwen3-235B-A22B-Think-2507 and three times OptMATH-Qwen2.5-32B. The smallest column result is 448, above the weighted bound of 8.
- Take five times the SIRL 32B residuals, subtract twice DeepSeek-V3.2-Think-685B and four times PEARL. The minimum is 1,237 against a bound of 11.

Component errors or different evaluation scopes by method remain possible. The check covers poster point estimates only. It does not recompute uncertainty, assess significance or count a related paper as an independent experiment.

## Source excerpts

**Authors and affiliations** · pixel rectangle from top left (1699, 298, 4020, 468)

![Authors and affiliations](view-1.png)

**Eight component scores and macro averages** · pixel rectangle from top left (1690, 656, 4400, 1336)

![Eight component scores and macro averages](view-2.png)

## Verification

The script uses Pillow to verify the file hash and compare each crop pixel for pixel. Check the manually transcribed entries against the crops before interpreting the calculations. No OCR is used.

```sh
python check.py
```

Original file SHA-256 `40a92e0ef4f7a74af508f08d8717110bf9beae16ade1d9804599d35f3dafd66b`
