[Index](../index.en.md) · [中文](ALOD.zh.md) · Tier 2

# The number of groups per row is described as the total sample count

**Real-Time Rendering Methods With Adaptive Levels of Detail for Fast Rendering of Parametric Objects on Modern GPUs**

Johannes Unterguggenberger, Lukas Lipp, Michael Wimmer, Markus Steinberger, Bernhard Kerbl, Markus Schütz

[IEEE TVCG 32(7), 4931–4944 (2026)](https://doi.org/10.1109/tvcg.2025.3638697) · [Full text](../papers/ALOD.pdf) · [Source PDF](https://www.cg.tuwien.ac.at/research/publications/2026/UNTERGUGGENBERGER-2026-ALOD/UNTERGUGGENBERGER-2026-ALOD-paper.pdf) · [Python](../checks/ALOD.py)

## Affiliation and source

Page 4931 lists Huawei Technologies among the affiliations of Johannes Unterguggenberger and Markus Steinberger. The TU Wien copy carries the IEEE TVCG pagination for volume 32, issue 7. First published on 2 December 2025, the article appears in the July 2026 issue.

## Where to look

On page 4937 (PDF page 7), the left column describes the u sample count for fixed v as the smallest multiple of N greater than tᵤ. It equates this with ⌈tᵤ/N⌉ and calls it the total sample count. Later the paragraph calls ⌈tᵤ/31⌉ the column count. Figure 7 on page 4935 and the right column on page 4937 explain which samples in a column write pixels.

## Calculation

Use tᵤ=256 from Figure 6 and N=31 from the text. Then ⌈256/31⌉ is 9. Since 31×8=248 and 31×9=279, the smallest multiple of 31 above 256 is 279. The value 9 is below the threshold and is not a multiple of 31.

Reading 9 as the column count agrees with the grouping in Figure 7. Each column has 32 sample positions. Only 31 subgroups write pixels, with the last one supplying neighboring data. Even a count restricted to positions that can write pixels requires 31 per column. The distinction between strictly greater and at least matters for exact multiples. This example avoids that ambiguity.

## Implications and limits

The two readings imply different sampling densities in a reimplementation. The diagram helps disambiguate them. The discrepancy concerns the description. We did not test the shader implementation or its performance.

## Page excerpts

[p. 1](../papers/ALOD.pdf#page=1)

![p. 1](../evidence/ALOD-1-p1.png)

[p. 1](../papers/ALOD.pdf#page=1)

![p. 1](../evidence/ALOD-2-p1.png)

[p. 5](../papers/ALOD.pdf#page=5)

![p. 5](../evidence/ALOD-3-p5.png)

[p. 5](../papers/ALOD.pdf#page=5)

![p. 5](../evidence/ALOD-4-p5.png)

[p. 7](../papers/ALOD.pdf#page=7)

![p. 7](../evidence/ALOD-5-p7.png)

[p. 7](../papers/ALOD.pdf#page=7)

![p. 7](../evidence/ALOD-6-p7.png)

SHA-256 · `77b50e5c3c5ec4fca914651a0d119abedae33037ffa0413d5f3d8eded846a91f`
