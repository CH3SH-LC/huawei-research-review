# ICLR 2026 · Review of Huawei-affiliated papers (supplement)

[中文索引](README.md)　·　[Repository](../README.md)　·　[Verification](VERIFY.md)　·　[Bilingual data](confirmed.csv)　·　[Sources and hashes](sources.csv)

These reviews cover papers outside the original set of 132 reports. See the [original index](../ICLR-2026/index.en.md) for the 90 retained there. The sets do not overlap.

This release contains **14 papers**. Each lists a Huawei affiliation in the byline and has at least one issue verifiable from the supplied evidence. Each paper counts once at its highest supported tier.

The findings concern specific published statements. They do not establish intent or misconduct. Screening continues. The included count cannot estimate a venue-wide or institution-wide issue rate.

| Tier | Papers |
|---|---:|
| I · A main claim needs revision or qualification | 1 |
| II · Local substantive issue | 10 |
| III · Label, citation or typographical issue | 3 |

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
| I062 | [Scaling Up, Speeding Up: A Benchmark of Speculative Decoding for Efficient LLM Test-Time Scaling](reports/I062.md) | Figure 3(a) gives about 6.30 at match length 11 where the text says above 9 | [PDF](papers/I062.pdf) · [Code](checks/I062.py) |
| I092 | [EVLP: Learning Unified Embodied Vision-Language Planner with Reinforced Supervised Fine-Tuning](reports/I092.md) | Equation (5) and Algorithm 2 differ by an outer minus sign on the total loss | [PDF](papers/I092.pdf) · [Code](checks/I092.py) |
| I112 | [K2-Agent: Co-Evolving Know-What and Know-How for Hierarchical Mobile Device Control](reports/I112.md) | Two baseline success rates in Table 8 disagree with the 116 task rows | [PDF](papers/I112.pdf) · [Code](checks/I112.py) |
| I133 | [Interference-Isolated Elastic Weight Consolidation and Knowledge Calibration for Incremental Object Detection](reports/I133.md) | The four groups in Table 6 give 41.45 against a reported total of 44.4 | [PDF](papers/I133.pdf) · [Code](checks/I133.py) |
| I137 | [Expertise Can Be Helpful for Reinforcement Learning-based Macro Placement](reports/I137.md) | Table 3 gives mean ranks inconsistent with all six designs taken together | [PDF](papers/I137.pdf) · [Code](checks/I137.py) |
| IX8C88392F8 | [LearNAT: Learning NL2SQL with AST-guided Task Decomposition  for Large Language Models](reports/IX8C88392F8.md) | The example asks about ages 15–17 but the answer uses enrollment for ages 5–17 | [PDF](papers/IX8C88392F8.pdf) · [Code](checks/IX8C88392F8.py) |
| IXF930C6E12 | [FlashDLM: Accelerating Diffusion Language Model Inference via Efficient KV Caching and Guided Diffusion](reports/IXF930C6E12.md) | The text assigns PiQA’s 34.1× speedup to math problems | [PDF](papers/IXF930C6E12.pdf) · [Code](checks/IXF930C6E12.py) |

## III · Label, citation or typographical issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I096 | [Contextual Causal Bayesian Optimisation](reports/I096.md) | The appendix also calls 27 intervenable variables purely contextual | [PDF](papers/I096.pdf) · [Code](checks/I096.py) |
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | Table 8 marks the lower F1 score as best | [PDF](papers/I131.pdf) · [Code](checks/I131.py) |
| I139 | [Bird's-eye-view Informed Reasoning Driver](reports/I139.md) | Affiliation 3 is repeated and author superscript 4 is unmatched | [PDF](papers/I139.pdf) · [Code](checks/I139.py) |
