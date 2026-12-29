# ICLR 2026 · Review of Huawei-affiliated papers (supplement)

[中文索引](README.md)　·　[Repository](../README.md)　·　[Verification](VERIFY.md)　·　[Bilingual data](confirmed.csv)　·　[Sources and hashes](sources.csv)

The [first review](../ICLR-2026/index.en.md) retained 90 of the 132 earlier reports. This supplement includes 14 more with newly verified issues. The earlier objections to those papers remain unconfirmed. The current total of 104 in that cohort includes 5 in Tier I, 85 in Tier II and 14 in Tier III. Other entries in this directory fall outside the original 132.

[Original 94 → I006](reports/I006.md) | [Original 109 → I023](reports/I023.md) | [Original 220 → I065](reports/I065.md) | [Original 232 → I056](reports/I056.md) | [Original 233 → I057](reports/I057.md) | [Original 244 → I001](reports/I001.md) | [Original 245 → I108](reports/I108.md) | [Original 246 → I046](reports/I046.md) | [Original 265 → I051](reports/I051.md) | [Original 295 → I048](reports/I048.md) | [Original 306 → I003](reports/I003.md) | [Original 346 → I044](reports/I044.md) | [Original 364 → I110](reports/I110.md) | [Original 1060 → I018](reports/I018.md)

This release contains **28 papers**. Each lists a Huawei affiliation in the byline and has at least one issue verifiable from the supplied evidence. Each paper counts once at its highest supported tier.

The findings concern specific published statements. They do not establish intent or misconduct. Screening continues. The included count cannot estimate a venue-wide or institution-wide issue rate.

| Tier | Papers |
|---|---:|
| I · A main claim needs revision or qualification | 2 |
| II · Local substantive issue | 14 |
| III · Label, citation or typographical issue | 12 |

## I · A main claim needs revision or qualification

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I023 | [ATTS: Asynchronous Test-Time Scaling via Conformal Prediction](reports/I023.md) | The set in (13) and (15) can cover the true answer less often than Theorem 1 guarantees | [PDF](papers/I023.pdf) · [Code](checks/I023.py) |
| I050 | [Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning](reports/I050.md) | The proof of Theorem 4.2 drops a divergence term, and the bounds do not imply joint maximization | [PDF](papers/I050.pdf) · [Code](checks/I050.py) |

## II · Local substantive issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| I001 | [UIS-Digger: Towards Comprehensive Research Agent Systems for Real-world Unindexed Information Seeking](reports/I001.md) | Figure 4 records crawl calls before training despite the claim of no calls | [PDF](papers/I001.pdf) · [Code](checks/I001.py) |
| I004 | [CASteer: Cross-Attention Steering for Controllable Concept Erasure](reports/I004.md) | The squared denominator below equation (2) breaks the norm guarantee in equation (5) | [PDF](papers/I004.pdf) · [Code](checks/I004.py) |
| I006 | [CoRA: Boosting Time Series Foundation Models for Multivariate Forecasting through Correlation-aware Adapter](reports/I006.md) | Theorem 2 equates absolute error with a possibly negative quantity, and truncation error can rise with degree | [PDF](papers/I006.pdf) · [Code](checks/I006.py) |
| I019 | [TyphoonMLA: A Mixed Naive-Absorb MLA Kernel For Shared Prefix](reports/I019.md) | Small batches contradict the claim of a lead at every batch size | [PDF](papers/I019.pdf) · [Code](checks/I019.py) |
| I049 | [Grounding-IQA: Grounding Multimodal Language Model for Image Quality Assessment](reports/I049.md) | The highest Manga109 score in supplementary Table 3 conflicts with the accompanying text | [PDF](papers/I049.pdf) · [Code](checks/I049.py) |
| I056 | [Beyond Speedup - Utilizing KV Cache for Sampling and Reasoning](reports/I056.md) | Two different pooling rules for the fast/slow thinking controller | [PDF](papers/I056.pdf) · [Code](checks/I056.py) |
| I057 | [OCR-Reasoning Benchmark: Unveiling the True Capabilities of MLLMs in Complex Text-Rich Image Reasoning](reports/I057.md) | The six category shares require at least 1,070 questions out of a reported 1,069 | [PDF](papers/I057.pdf) · [Code](checks/I057.py) |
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
| I003 | [Multimodal LLM-assisted Evolutionary Search for Programmatic Control Policies](reports/I003.md) | Table 1 gives only the mean for each test task despite describing best runs and standard errors | [PDF](papers/I003.pdf) · [Code](checks/I003.py) |
| I018 | [CollectiveKV: Decoupling and Sharing Collaborative Information in Sequential Recommendation](reports/I018.md) | The indexing dimension switches from g to c within the latency analysis | [PDF](papers/I018.pdf) · [Code](checks/I018.py) |
| I044 | [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](reports/I044.md) | Five interval pairs switch order in Tables 1 and 2, and Table 5 transposes letters in ARGOS | [PDF](papers/I044.pdf) · [Code](checks/I044.py) |
| I046 | [ToolACE-MT: Non-Autoregressive Generation for Agentic Multi-Turn Interaction](reports/I046.md) | Table 6 misspells Selection, and one name on page 1 has no affiliation number | [PDF](papers/I046.pdf) · [Code](checks/I046.py) |
| I048 | [One Demo Is All It Takes: Planning Domain Derivation with LLMs from A Single Demonstration](reports/I048.md) | Table 6 labels both timing columns o1-TAMP, and B.21 points to the wrong backbone comparison | [PDF](papers/I048.pdf) · [Code](checks/I048.py) |
| I051 | [BLADE: Block-Sparse Attention Meets Step Distillation for Efficient Video Generation](reports/I051.md) | Table 5 puts fractional sparsity values under a percent heading | [PDF](papers/I051.pdf) · [Code](checks/I051.py) |
| I065 | [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](reports/I065.md) | Table 11 names SWE-Bench in the caption but has no row for it | [PDF](papers/I065.pdf) · [Code](checks/I065.py) |
| I096 | [Contextual Causal Bayesian Optimisation](reports/I096.md) | The appendix also calls 27 intervenable variables purely contextual | [PDF](papers/I096.pdf) · [Code](checks/I096.py) |
| I108 | [CHROMA: Consistent Harmonization of Multi-View Appearance via Bilateral Grid Prediction](reports/I108.md) | Figure 2 and Section 3.2 use N for different frame counts | [PDF](papers/I108.pdf) · [Code](checks/I108.py) |
| I110 | [Reasoning-Aligned Perception Decoupling for Scalable Multi-modal Reasoning](reports/I110.md) | Tables 10, 11 and 13 transpose the letters in GRPO | [PDF](papers/I110.pdf) · [Code](checks/I110.py) |
| I131 | [Test-Time Poisoned Sample Detection by Exploiting Shallow Malicious Matching in Backdoored CLIP](reports/I131.md) | Table 8 marks the lower F1 score as best | [PDF](papers/I131.pdf) · [Code](checks/I131.py) |
| I139 | [Bird's-eye-view Informed Reasoning Driver](reports/I139.md) | Affiliation 3 is repeated and author superscript 4 is unmatched | [PDF](papers/I139.pdf) · [Code](checks/I139.py) |
