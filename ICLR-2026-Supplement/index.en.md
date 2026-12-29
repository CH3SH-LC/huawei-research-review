# ICLR 2026 · Review of Huawei-affiliated papers (supplement)

[中文索引](README.md)　·　[Repository](../README.md)　·　[Verification](VERIFY.md)　·　[Bilingual data](confirmed.csv)　·　[Sources and hashes](sources.csv)

These reviews cover papers outside the original set of 132 reports. See the [original index](../ICLR-2026/index.en.md) for the 90 retained there. The sets do not overlap.

This release contains **5 papers**. Each lists a Huawei affiliation in the byline and has at least one issue verifiable from the supplied evidence. Each paper counts once at its highest supported tier.

The findings concern specific published statements. They do not establish intent or misconduct. Screening continues. The included count cannot estimate a venue-wide or institution-wide issue rate.

| Tier | Papers |
|---|---:|
| I · A main claim needs revision or qualification | 1 |
| II · Local substantive issue | 3 |
| III · Label, citation or typographical issue | 1 |

## I · A main claim needs revision or qualification

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I050 | [Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning](reports/I050.md) | The proof of Theorem 4.2 drops a divergence term, and the bounds do not imply joint maximization | [PDF](papers/I050.pdf) · [Code](checks/I050.py) |

## II · Local substantive issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I004 | [CASteer: Cross-Attention Steering for Controllable Concept Erasure](reports/I004.md) | The squared denominator below equation (2) breaks the norm guarantee in equation (5) | [PDF](papers/I004.pdf) · [Code](checks/I004.py) |
| I019 | [TyphoonMLA: A Mixed Naive-Absorb MLA Kernel For Shared Prefix](reports/I019.md) | Small batches contradict the claim of a lead at every batch size | [PDF](papers/I019.pdf) · [Code](checks/I019.py) |
| I049 | [Grounding-IQA: Grounding Multimodal Language Model for Image Quality Assessment](reports/I049.md) | The highest Manga109 score in supplementary Table 3 conflicts with the accompanying text | [PDF](papers/I049.pdf) · [Code](checks/I049.py) |

## III · Label, citation or typographical issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | Table 8 marks the lower F1 score as best | [PDF](papers/I131.pdf) · [Code](checks/I131.py) |
