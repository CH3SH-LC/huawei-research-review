# Shared column weights cannot reproduce 0.391 for Weight Avg in Table 2

**S²MoE: Shared-Subspace Mixture of Sparse Experts for Model Merging**  
NeurIPS 2026 poster · H6F5E2C9F786469 · Tier 2

[Original file](original.png) · [Conference source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152479.png) · [check.py](check.py)

Hao Jiang and Guojie Zhu carry marker 4 for Huawei Technologies Ltd. in the header.

## Evidence

Table 2 on the right covers five task groups for LLaMA-3.2-3B. Weight Avg names the method. AVG is the aggregate column.

The entries 0.378, 0.242, 0.192, 0.431 and 0.398 sum to 1.641. Their equal mean is 0.3282, which is 0.0628 below the displayed 0.391. The other six rows are within 0.001 of their equal means.

Even unequal weights cannot work if all rows share them. Subtract the row AVG from each cell in units of 0.001. With nonnegative weights summing to one and half-unit rounding on both components and AVG, the absolute weighted residual is at most one. Take four times the Task Arith. residuals, subtract four times SMILE and subtract Weight Avg. The five results are 33, 169, 35, 48 and 21. The minimum of 21 exceeds the weighted bound of 4+4+1=9.

Equal weighting of the displayed columns gives 0.547 for S²MoE. Its margin over Weight Avg rises from 0.155 to 0.2188 without changing the order. A component error or a method-specific scope would require source data to resolve. Boundary rounding in other rows is excluded.

## Source excerpts

**Authors and affiliations** · pixel rectangle from top left (122, 274, 3100, 451)

![Authors and affiliations](view-1.png)

**Five components and AVG in Table 2** · pixel rectangle from top left (2903, 1418, 4115, 1817)

![Five components and AVG in Table 2](view-2.png)

## Verification

The script uses Pillow to verify the file hash and compare each crop pixel for pixel. Check the manually transcribed entries against the crops before interpreting the calculations. No OCR is used.

```sh
python check.py
```

Original file SHA-256 `607fbe8ae02209d2117f196c14314dc916c8d873cd363f0032ab31c9ee2d441b`
