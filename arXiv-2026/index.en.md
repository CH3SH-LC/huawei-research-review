# 2026 · Review of Huawei-affiliated preprints

[中文](README.md)　·　[Home](../README.md)　·　[Data](confirmed.csv)　·　[Sources](sources.csv)　·　[Verification](VERIFY.md)

These reviews cover the specified versions of signed preprints. They do not establish conference affiliation, acceptance or publication status.

This group is excluded from conference and journal totals.

Each paper counts once at its highest verified tier. The findings establish neither intent nor misconduct.

| Author status | I | II | III | Total |
|---|---:|---:|---:|---:|
| Other signed preprints | 0 | 25 | 8 | 33 |
| All | 0 | 25 | 8 | 33 |

I · A main claim needs revision or qualification

II · Local substantive issue

III · Label, citation or typographical issue

## Other signed preprints

| Tier | Paper and review | Finding | Files |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](reports/R260210999.md)<br>2602.10999v1 | Table 9 lists 1,616 tasks across 29 repositories, 39 fewer than its caption | [PDF](papers/R260210999.pdf) · [Code](checks/R260210999.py) |
| II | [StreamCacheVGGT: Streaming Visual Geometry Transformers with Robust Scoring and Hybrid Cache Compression](reports/R260415237.md)<br>2604.15237v2 | At 200K on ETH3D the method beats OVGGT at that budget, but several listed baselines have lower errors | [PDF](papers/R260415237.pdf) · [Code](checks/R260415237.py) |
| II | [Claw-Anything: Benchmarking Always-On Personal Assistants with Broader Access to User's Digital World](reports/R260526086.md)<br>2605.26086v1 | The Claude Sonnet 4.5 subgroup rates cannot yield 28.0% in Table 2 | [PDF](papers/R260526086.pdf) · [Code](checks/R260526086.py) |
| II | [IMUG-Bench: Benchmarking Unified Multimodal Models on Interleaved Understanding and Generation](reports/R260609169.md)<br>2606.09169v1 | Five tasks in Table 5 list only one output modality despite the per-sample interleaving claim | [PDF](papers/R260609169.pdf) · [Code](checks/R260609169.py) |
| II | [OmniOPSD: Rationale-Privileged On-Policy Self-Distillation for Affective Computing](reports/R260615920.md)<br>2606.15920v3 | The OPPO mean in Table 1 disagrees with its nine component scores | [PDF](papers/R260615920.pdf) · [Code](checks/R260615920.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](reports/R260719223.md)<br>2607.19223v3 | Tables 1 and 8 each contain a dataset-level exception to the stated speedup advantage | [PDF](papers/R260719223.pdf) · [Code](checks/R260719223.py) |
| II | [ACRL: Adaptive Control of Training-Inference Discrepancy for Stable Reinforcement Learning](reports/R260724062.md)<br>2607.24062v1 | A larger absolute token probability gap can produce a smaller weight adjustment | [PDF](papers/R260724062.pdf) · [Code](checks/R260724062.py) |
| II | [SlimVLM: Sensitivity-aware Dynamic Structured Pruning with Adaptive Visual Token Selection for Efficient Vision-Language Models](reports/R260803580.md)<br>2608.03580v1 | The nine relative scores for Wanda-sp in Table 1 average 46.66%, versus 55.23% printed | [PDF](papers/R260803580.pdf) · [Code](checks/R260803580.py) |
| II | [KV-Pipe: On the Relation Between KV Sharing and Pipeline Parallel Efficiency in LLMs](reports/R260815943.md)<br>2608.15943v2 | Iteration-time reductions use inconsistent denominators across three settings | [PDF](papers/R260815943.pdf) · [Code](checks/R260815943.py) |
| II | [SHIFT-LLM: Distribution Shift Correction in Depth-Pruned LLMs](reports/R260825068.md)<br>2608.25068v1 | Two seven-task averages disagree with Tables 4 and 12, affecting the stated fine-tuning gain | [PDF](papers/R260825068.pdf) · [Code](checks/R260825068.py) |
| II | [Correlation-Aware Structured Pruning for Large Language Models](reports/R260922131.md)<br>2609.22131v1 | The reported FLAP mean is too low at 20% pruning | [PDF](papers/R260922131.pdf) · [Code](checks/R260922131.py) |
| II | [QiYao-M: Multimodal Time Series Foundation Model with Role-Aware Modeling of Endogenous and Exogenous Modalities](reports/R260934842.md)<br>2609.34842v1 | The four CALF errors on Climate do not average to the reported MAE | [PDF](papers/R260934842.pdf) · [Code](checks/R260934842.py) |
| II | [AVSG: Accelerated Vectorized Sparse Gather for Efficient KV Cache Offload in Sparse-Attention LLM Serving](reports/R260937538.md)<br>2609.37538v2 | Table 2 implies about 2.50 GB more HBM per chip, while the text reports about 4 GB | [PDF](papers/R260937538.pdf) · [Code](checks/R260937538.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](reports/R260937889.md)<br>2609.37889v1 | The six scores in Table 8’s default row cannot yield 70.67 | [PDF](papers/R260937889.pdf) · [Code](checks/R260937889.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](reports/R261006011.md)<br>2610.06011v1 | Table 5 shows acceptance gains on six and five datasets, one more than stated in each case | [PDF](papers/R261006011.pdf) · [Code](checks/R261006011.py) |
| II | [Kronecker Product Attention: Memory-Efficient KV Compression via Structured Factorization](reports/R261012657.md)<br>2610.12657v1 | A less balanced head split does not always increase compression in Eq. (10) | [PDF](papers/R261012657.pdf) · [Code](checks/R261012657.py) |
| II | [CrossPortrait: Cross-Species Portrait Animation via Adversarial Motion Alignment](reports/R261017532.md)<br>2610.17532v2 | Selected preference rates require at least 571 comparisons under the stated protocol, exceeding the reported 500 | [PDF](papers/R261017532.pdf) · [Code](checks/R261017532.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](reports/R261020538.md)<br>2610.20538v1 | Three baseline scores differ across tables, and the HTML discussion names two leaders | [PDF](papers/R261020538.pdf) · [Code](checks/R261020538.py) |
| II | [ECHO: Emergent Common-Mode Hidden Offsets Drive Vocabulary Collapse in Preference Optimization](reports/R261029410.md)<br>2610.29410v1 | Proposition 2 omits curvature from the pairwise logistic loss itself | [PDF](papers/R261029410.pdf) · [Code](checks/R261029410.py) |
| II | [Specification-Aware Predictive Uncertainty Decomposition](reports/R261102956.md)<br>2611.02956v1 | Appendix M lacks the cited comparison across six entropy estimators | [PDF](papers/R261102956.pdf) · [Code](checks/R261102956.py) |
| II | [O$^2$PD: Overlap-Gated On-Policy Distillation on Reliable Prefix](reports/R261107731.md)<br>2611.07731v1 | ESR trails OPD on the second pair, and Algorithm 1 overwrites the prefix loss | [PDF](papers/R261107731.pdf) · [Code](checks/R261107731.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](reports/R261107976.md)<br>2611.07976v2 | Five baseline rates in Table 1 cannot be rounded from the stated single-run question counts | [PDF](papers/R261107976.pdf) · [Code](checks/R261107976.py) |
| II | [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](reports/R261122113.md)<br>2611.22113v4 | The gain range in §4.4 omits the two-pass refresh results | [PDF](papers/R261122113.pdf) · [Code](checks/R261122113.py) |
| II | [From Rewarding What Models Say to How They Think: Attention Process Reward Model for LLM Reinforcement Learning](reports/R261130627.md)<br>2611.30627v1 | The explanation of Table 7 mixes two different ablation rows | [PDF](papers/R261130627.pdf) · [Code](checks/R261130627.py) |
| II | [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](reports/R261200862.md)<br>2612.00862v1 | Table 9 implies a high-priority share of 30.8%, compared with 32.4% in the text | [PDF](papers/R261200862.pdf) · [Code](checks/R261200862.py) |
| III | [LifeBench: A Benchmark for Long-Horizon Multi-Source Memory](reports/R260303781.md)<br>2603.03781v1 | The text presents the mean event count as a fixed total for every user | [PDF](papers/R260303781.pdf) · [Code](checks/R260303781.py) |
| III | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](reports/R260934971.md)<br>2609.34971v2 | The same ablation scores 0.08 in Table 11 and 0.09 in the text | [PDF](papers/R260934971.pdf) · [Code](checks/R260934971.py) |
| III | [Spatial Grafting: Grounding 3D Features for Flow-Matching Robot Policies](reports/R260935249.md)<br>2609.35249v1 | Table VIII omits the promised per-task results for Spatial Forcing | [PDF](papers/R260935249.pdf) · [Code](checks/R260935249.py) |
| III | [Beam Search as Test-Time Self-Distillation via Counterfactual Contexts](reports/R260937041.md)<br>2609.37041v1 | Table 6 reverses the low and high α labels | [PDF](papers/R260937041.pdf) · [Code](checks/R260937041.py) |
| III | [Discrete Annotation, Continuous Preference: Rethinking Supervision for Accurate and Generalizable Aesthetic Image Cropping](reports/R261000582.md)<br>2610.00582v1 | Table 4 describes selection among one to three choices as a single best pick | [PDF](papers/R261000582.pdf) · [Code](checks/R261000582.py) |
| III | [Adaptive Look, Flexible Thought: Learning How and How Long to Think in Multimodal Reasoning](reports/R261015810.md)<br>2610.15810v1 | Table 1 mislabels the top scores in two columns | [PDF](papers/R261015810.pdf) · [Code](checks/R261015810.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](reports/R261024791.md)<br>2610.24791v3 | The two ablation discussions classify audio quality (AQ) differently | [PDF](papers/R261024791.pdf) · [Code](checks/R261024791.py) |
| III | [DramaVQA: Probing Detailed Understanding of Ultra-Long TV Dramas](reports/R261100769.md)<br>2611.00769v2 | The DramaVQA-XL face count in Table 4 has two decimal points | [PDF](papers/R261100769.pdf) · [Code](checks/R261100769.py) |
