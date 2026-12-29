# 2026 · Review of Huawei-affiliated preprints

[中文](README.md)　·　[Home](../README.md)　·　[Data](confirmed.csv)　·　[Sources](sources.csv)　·　[Verification](VERIFY.md)

These reviews cover the specified versions of signed preprints. They do not establish conference affiliation, acceptance or publication status.

This group is excluded from conference and journal totals.

Each paper counts once at its highest verified tier. The findings establish neither intent nor misconduct.

| Author status | I | II | III | Total |
|---|---:|---:|---:|---:|
| Other signed preprints | 0 | 14 | 4 | 18 |
| All | 0 | 14 | 4 | 18 |

I · A main claim needs revision or qualification

II · Local substantive issue

III · Label, citation or typographical issue

## Other signed preprints

| Tier | Paper and review | Finding | Files |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](reports/R260210999.md)<br>2602.10999v1 | Table 9 lists 1,616 tasks across 29 repositories, 39 fewer than its caption | [PDF](papers/R260210999.pdf) · [Code](checks/R260210999.py) |
| II | [IMUG-Bench: Benchmarking Unified Multimodal Models on Interleaved Understanding and Generation](reports/R260609169.md)<br>2606.09169v1 | Five tasks in Table 5 list only one output modality despite the per-sample interleaving claim | [PDF](papers/R260609169.pdf) · [Code](checks/R260609169.py) |
| II | [OmniOPSD: Rationale-Privileged On-Policy Self-Distillation for Affective Computing](reports/R260615920.md)<br>2606.15920v3 | The OPPO mean in Table 1 disagrees with its nine component scores | [PDF](papers/R260615920.pdf) · [Code](checks/R260615920.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](reports/R260719223.md)<br>2607.19223v3 | Tables 1 and 8 each contain a dataset-level exception to the stated speedup advantage | [PDF](papers/R260719223.pdf) · [Code](checks/R260719223.py) |
| II | [AVSG: Accelerated Vectorized Sparse Gather for Efficient KV Cache Offload in Sparse-Attention LLM Serving](reports/R260937538.md)<br>2609.37538v2 | Table 2 implies about 2.50 GB more HBM per chip, while the text reports about 4 GB | [PDF](papers/R260937538.pdf) · [Code](checks/R260937538.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](reports/R260937889.md)<br>2609.37889v1 | The six scores in Table 8’s default row cannot yield 70.67 | [PDF](papers/R260937889.pdf) · [Code](checks/R260937889.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](reports/R261006011.md)<br>2610.06011v1 | Table 5 shows acceptance gains on six and five datasets, one more than stated in each case | [PDF](papers/R261006011.pdf) · [Code](checks/R261006011.py) |
| II | [Kronecker Product Attention: Memory-Efficient KV Compression via Structured Factorization](reports/R261012657.md)<br>2610.12657v1 | A less balanced head split does not always increase compression in Eq. (10) | [PDF](papers/R261012657.pdf) · [Code](checks/R261012657.py) |
| II | [CrossPortrait: Cross-Species Portrait Animation via Adversarial Motion Alignment](reports/R261017532.md)<br>2610.17532v2 | Selected preference rates require at least 571 comparisons under the stated protocol, exceeding the reported 500 | [PDF](papers/R261017532.pdf) · [Code](checks/R261017532.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](reports/R261020538.md)<br>2610.20538v1 | Three baseline scores differ across tables, and the HTML discussion names two leaders | [PDF](papers/R261020538.pdf) · [Code](checks/R261020538.py) |
| II | [O$^2$PD: Overlap-Gated On-Policy Distillation on Reliable Prefix](reports/R261107731.md)<br>2611.07731v1 | ESR trails OPD on the second pair, and Algorithm 1 overwrites the prefix loss | [PDF](papers/R261107731.pdf) · [Code](checks/R261107731.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](reports/R261107976.md)<br>2611.07976v2 | Five baseline rates in Table 1 cannot be rounded from the stated single-run question counts | [PDF](papers/R261107976.pdf) · [Code](checks/R261107976.py) |
| II | [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](reports/R261122113.md)<br>2611.22113v4 | The gain range in §4.4 omits the two-pass refresh results | [PDF](papers/R261122113.pdf) · [Code](checks/R261122113.py) |
| II | [From Rewarding What Models Say to How They Think: Attention Process Reward Model for LLM Reinforcement Learning](reports/R261130627.md)<br>2611.30627v1 | The explanation of Table 7 mixes two different ablation rows | [PDF](papers/R261130627.pdf) · [Code](checks/R261130627.py) |
| III | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](reports/R260934971.md)<br>2609.34971v2 | The same ablation scores 0.08 in Table 11 and 0.09 in the text | [PDF](papers/R260934971.pdf) · [Code](checks/R260934971.py) |
| III | [Discrete Annotation, Continuous Preference: Rethinking Supervision for Accurate and Generalizable Aesthetic Image Cropping](reports/R261000582.md)<br>2610.00582v1 | Table 4 describes selection among one to three choices as a single best pick | [PDF](papers/R261000582.pdf) · [Code](checks/R261000582.py) |
| III | [Adaptive Look, Flexible Thought: Learning How and How Long to Think in Multimodal Reasoning](reports/R261015810.md)<br>2610.15810v1 | Table 1 mislabels the top scores in two columns | [PDF](papers/R261015810.pdf) · [Code](checks/R261015810.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](reports/R261024791.md)<br>2610.24791v3 | The two ablation discussions classify audio quality (AQ) differently | [PDF](papers/R261024791.pdf) · [Code](checks/R261024791.py) |
