[Index](../index.en.md) · [中文](xu26a.zh.md) · Tier 2

# Table 1 understates GPT-Select accuracy, reducing the Qwen2.5-3B gap from 20.3 to about 5.9 points on recalculation

**Teaching LLMs According to Their Aptitude: Adaptive Switching Between CoT and TIR for Mathematical Problem Solving**

Xin Xu, Yan Xu, Tianhao Chen, Yuchen Yan, Chengwu Liu, Zaoyu Chen, Yufei Wang, Yichun Yin, Yasheng Wang, Qun Liu, Lu Yin

[PMLR 328 (CPAL 2026), 1025–1048](https://proceedings.mlr.press/v328/xu26a.html) · [Full text](../papers/xu26a.pdf) · [Published PDF](https://raw.githubusercontent.com/mlresearch/v328/main/assets/xu26a/xu26a.pdf) · [Python](../checks/xu26a.py)

[evaluate.py L85–87](https://github.com/XinXU-USTC/TATA/blob/67b32fd88aa07f3a476164c53ae575b55909486f/src/eval/evaluate.py#L85-L87) · [Source excerpt](../evaluation-excerpt.txt)

## Affiliation and source

On p. 1, superscript 2 links Yan Xu, Yufei Wang, Yichun Yin, Yasheng Wang, Lifeng Shang and Qun Liu to Huawei Noah’s Ark Lab. This review covers the CPAL 2026 paper in PMLR volume 328.

## Where to look

See the GPT-Select rows for Qwen2.5-3B and Qwen2.5Math-7B in Table 1 on p. 7, and the LLaMA-3-8B CoT + TIR token row in Table 10 on p. 21. Both captions define OOD AVG over the four out-of-domain tasks and AVG over all six tasks.

## Calculation

For Qwen2.5-3B, GPT-Select scores 86.2, 79.0, 38.9 and 17.3 out of domain, averaging 55.35. Adding 81.4 and 53.6 gives a six-task mean of 59.4. The table reports 33.8 and 45.0. For Qwen2.5Math-7B, the same calculation gives 60.875 and 66.05 versus 60.7 and 65.9. Table 10 gives 421.1 and 410.0 tokens versus calculated means of 426.1 and 413.3. All six gaps exceed the 0.1 tolerance from rounding both inputs and means to one decimal place.

## Implications and limits

TATA averages about 65.3 on Qwen2.5-3B. The task scores imply a lead of about 5.9 percentage points over GPT-Select, preserving the ranking. Lines 85–87 of the authors’ evaluate.py average score columns within a dataset. Those lines cannot verify aggregation across datasets. The discrepancies do not identify which original scores to revise.

## Page excerpts

[p. 1](../papers/xu26a.pdf#page=1)

![p. 1](../evidence/xu26a-1-p1.png)

[p. 7](../papers/xu26a.pdf#page=7)

![p. 7](../evidence/xu26a-2-p7.png)

[p. 21](../papers/xu26a.pdf#page=21)

![p. 21](../evidence/xu26a-3-p21.png)

SHA-256 · `eff094cfe082553fcce083a6c89ea6323628b0d116b6fac324d3815bc29e13fd`
