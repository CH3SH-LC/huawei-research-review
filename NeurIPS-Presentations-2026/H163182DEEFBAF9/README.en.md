# The 15 WorldCoder-Core shares total 92.3%

**WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis**  
NeurIPS 2026 poster · H163182DEEFBAF9 · Tier 2

[Original file](original.png) · [Conference source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/139687.png) · [check.py](check.py)

Yubin Wang, Haitao Yang, Yuxiang Zhang and Bin Wang have marker 3 for Huawei Noah’s Ark Lab in the header.

## Evidence

The lower-left ring chart is labeled WorldCoder-Core, N = 205. It divides 15 domains among Application, Simulation and Rendering. The adjacent Dev, Robust and Extended counts describe other sets.

Application lists 8.9, 8.4, 8.4, 6.9 and 5.9 for a total of 38.5%. Simulation lists 12.7, 6.8, 5.4, 4.4 and 1.5 for 30.8%. Rendering lists 6.3, 5.9, 5.9, 4.4 and 0.5 for 23.0%. Together they cover 92.3%, leaving 7.7 percentage points of the ring unexplained.

Rounding 15 values to one decimal can account for at most 0.75 percentage points. If the denominator is 205 equally weighted tasks, the first four Application labels cannot be obtained from integer counts, while 12 tasks can yield the fifth label of 5.9%. For game, 18/205 is about 8.78% and 19/205 about 9.27%. Neither rounds to 8.9%.

The key lists no residual category. The total concerns the chart alone. The integer check assumes equal task weights. It does not establish any number of missing tasks or change the reported evaluation scores.

## Source excerpts

**Authors and affiliations** · pixel rectangle from top left (1280, 270, 3910, 588)

![Authors and affiliations](view-1.png)

**Core ring chart and the three sets of labels** · pixel rectangle from top left (1080, 2300, 1815, 2775)

![Core ring chart and the three sets of labels](view-2.png)

## Verification

The script uses Pillow to verify the file hash and compare each crop pixel for pixel. Check the manually transcribed entries against the crops before interpreting the calculations. No OCR is used.

```sh
python check.py
```

Original file SHA-256 `9741ddfd59b9dacb4eaee08916c212d6f5a0333ce7c01ed392996a57fc097ffe`
