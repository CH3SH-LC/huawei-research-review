# ICLR 2027 · Review of public Huawei-affiliated author manuscripts

[中文](README.md)　·　[Home](../README.md)　·　[Data](confirmed.csv)　·　[Sources](sources.csv)　·　[Verification](VERIFY.md)

This index includes public manuscripts that explicitly mention ICLR 2027 in the paper, version record or author announcement, list a Huawei affiliation in the PDF and have a verified issue. No anonymous submission is attributed to an author or institution on the basis of a title match.

The review covers 49 signed manuscripts totalling 1,343 pages. It covers the text and appendices of 47 manuscripts and selected material in 2. There are 29 reports. The other 20 manuscripts have no confirmed issue within the scope checked and appear only in the coverage list.

[Reviewed manuscripts and scope](reviewed.csv)

| Author statement | Reviewed | Text and appendices | Limited scope | With findings | No confirmed finding |
|---|---:|---:|---:|---:|---:|
| Acceptance or conference publication reported | 42 | 40 | 2 | 24 | 18 |
| Submission or review reported only | 7 | 7 | 0 | 5 | 2 |

[43 groups across 29 reports, including 2 assumption-dependent checks](findings.en.md) · [CSV](findings.csv) · [Revision history](history/index.en.md)

[Check every report offline](verify_findings.py)　From the repository root, run `python ICLR-2027-AuthorVersions/verify_findings.py --images`. Omit `--images` to skip rendering. The script checks the indexes, files and calculations. Interpretations still require reading the cited pages.

No model retraining or large-scale evaluations were run. When a number could not be reproduced, the report states the calculation rule and alternative explanations that could change the interpretation.

[Source details](venue-evidence.csv)　·　[Direct records only](direct-sources.csv)　·　[Revision check](editions.csv)

Direct records cover 47 papers. Of these, 40 report acceptance or publication and 7 report submission or review only. We documented issues in 28. A further 2 are supported by indexed announcement excerpts only, including 1 with findings. Filtering these sources changes the conference subset, not the evidence for a paper-level finding.

On 2026-12-29, the latest arXiv version numbers matched 49 archived manuscripts. This comparison checks version numbers only. It does not establish the conference version.

The status labels reflect the authors’ statements. The counts do not establish official acceptance totals or the prevalence of errors at the conference or institution.

Each paper counts once at its highest verified tier. The findings establish neither intent nor misconduct.

This index links to 29 distinct reports. The manuscript or its record identifies the conference for 11. Author announcements supply the link for 18 more, which share reports with the preprint directory.

These totals include the manuscripts linked to author announcements at the end of this page.

| Author status | I | II | III | Total |
|---|---:|---:|---:|---:|
| Authors report acceptance or conference publication | 0 | 19 | 5 | 24 |
| Authors report submission or review only | 0 | 4 | 1 | 5 |
| All | 0 | 23 | 6 | 29 |

I · A main claim needs revision or qualification

II · Local substantive issue

III · Label, citation or typographical issue

## Authors report acceptance or conference publication

| Tier | Paper and review | Finding | Files |
|---|---|---|---|
| II | [DiffMath: Symbol- and Graph-Aware Latent Diffusion Transformer for Handwritten Mathematical Expression Generation](reports/R260619939.md)<br>2606.19939v3 | Three Table 2 exact-match rates cannot be obtained by counting each test expression once | [PDF](papers/R260619939.pdf) · [Code](checks/R260619939.py) |
| II | [The Non-Player Character Bank](reports/R261228679.md)<br>2612.28679v1 | The state-following count in Table 32 falls 34 cases short of the total in Figure 3 | [PDF](papers/R261228679.pdf) · [Code](checks/R261228679.py) |
| II | [Flexible Reveal-Orders for Reinforcement Learning of Masked Diffusion Language Models](reports/R261235007.md)<br>2612.35007v1 | Three points below the baseline in Figure 3 have positive gains in Table 5 | [PDF](papers/R261235007.pdf) · [Code](checks/R261235007.py) |
| II | [SIEVE: Estimate-Aware Clustering in the Query-Induced Space for Sparse Attention](reports/R261240324.md)<br>2612.40324v1 | Algorithm 1 can normalize a zero vector even with positive definite query matrices | [PDF](papers/R261240324.pdf) · [Code](checks/R261240324.py) |
| III | [AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration](reports/R261237562.md)<br>2612.37562v1 | Table 17 points to Table 1 for a word error rate that Table 1 does not report | [PDF](papers/R261237562.pdf) · [Code](checks/R261237562.py) |
| III | [InkFlow: Beyond Style Transfer via Writing Flow Learning for Online Handwriting Generation](reports/R261239032.md)<br>2612.39032v1 | Figure 5 drops the final B from the dataset name | [PDF](papers/R261239032.pdf) · [Code](checks/R261239032.py) |

## Authors report submission or review only

| Tier | Paper and review | Finding | Files |
|---|---|---|---|
| II | [Redundant or Necessary? A Benchmark for Detecting Redundant Steps in Agent Trajectories](reports/R260529893.md)<br>2605.29893v2 | The Phase 1 mean does not reconcile with the final sample count | [PDF](papers/R260529893.pdf) · [Code](checks/R260529893.py) |
| II | [AIM-ZO: Activation-Informed Subspace Maintenance for Zeroth-Order LLM Fine-Tuning](reports/R260935257.md)<br>2609.35257v1 | Eight of twelve entries in two rows of Table 29 match five seeds, whereas H.2 specifies three | [PDF](papers/R260935257.pdf) · [Code](checks/R260935257.py) |
| II | [The Domain Is a Residue: Adapting Self-Supervised Features, Not Generators](reports/R260937330.md)<br>2609.37330v1 | A detection score of 0.153 does not establish that one sixth of the objects survived | [PDF](papers/R260937330.pdf) · [Code](checks/R260937330.py) |
| II | [Probability-Signature Dynamics: Unpacking Modular Addition Learning Within Two-Layer Networks](reports/R261011833.md)<br>2610.11833v1 | Proposition 2 allows tied blow-up times, but the proof assigns all energy to one frequency | [PDF](papers/R261011833.pdf) · [Code](checks/R261011833.py) |
| III | [Salvation Lies Within: Eliciting Inherent Style Transfer in Step-Distilled Diffusion Models](reports/R261005066.md)<br>2610.05066v4 | Two background citations point to retrosynthesis prediction and language model decoding | [PDF](papers/R261005066.pdf) · [Code](checks/R261005066.py) |

## Additional conference papers identified by authors

The archived manuscript may predate the announcement. Each review applies only to the supplied version. Count the papers below once across the two indexes.

| Tier | Paper and review | Finding | Evidence |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](../arXiv-2026/reports/R260210999.md)<br>2602.10999v1 | Table 9 lists 1,616 tasks across 29 repositories, 39 fewer than its caption | [Author statement](https://github.com/LiberCoders/CLI-Gym/blob/77e94db8abc45ee5cb1bc6eb5240eadca7065699/README.md#L28)<br>Author announcement · [PDF](../arXiv-2026/papers/R260210999.pdf) · [Code](../arXiv-2026/checks/R260210999.py) |
| II | [BrowseComp-$V^3$: A Visual, Vertical, and Verifiable Benchmark for Multimodal Browsing Agents](../arXiv-2026/reports/R260212876.md)<br>2602.12876v2 | Four mean success rates in Table 2 do not reconcile with the question counts in Figure 2 | [Author statement](https://jiepengzhou.github.io/)<br>Jiepeng Zhou · entry links to preprint · [PDF](../arXiv-2026/papers/R260212876.pdf) · [Code](../arXiv-2026/checks/R260212876.py) |
| II | [OmniaBench: Benchmarking General AI Agents Across Diverse Scenarios](../arXiv-2026/reports/R260714989.md)<br>2607.14989v1 | Tool and entity averages disagree with task counts in both dataset summaries | [Author statement](https://gao-hongcheng.github.io/)<br>Hongcheng Gao · entry links to preprint · [PDF](../arXiv-2026/papers/R260714989.pdf) · [Code](../arXiv-2026/checks/R260714989.py) |
| II | [RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](../arXiv-2026/reports/R260718060.md)<br>2607.18060v3 | Two baseline totals do not follow the common weighting rule in Table 1 | [Author statement](https://github.com/markli1hoshipu/markli1hoshipu/blob/2c9108d71ca40f640c05bc9048552998c381fdd5/README.md)<br>Zhiyuan Li · entry links to preprint · [PDF](../arXiv-2026/papers/R260718060.pdf) · [Code](../arXiv-2026/checks/R260718060.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](../arXiv-2026/reports/R260719223.md)<br>2607.19223v3 | Table 1 marks 1.59× as best on GSM8K even though another method records 1.60× | [Author statement](https://www.lamda.nju.edu.cn/qianyy/)<br>Yu-Yang Qian · entry links to preprint · [PDF](../arXiv-2026/papers/R260719223.pdf) · [Code](../arXiv-2026/checks/R260719223.py) |
| II | [EviSplat: Preserving Multi-View Evidence in 3D Gaussian Splatting for Open-Vocabulary Segmentation](../arXiv-2026/reports/R260934853.md)<br>2609.34853v1 | Figure C.3 storage labels conflict with the stated exclusion of shared storage | [Author statement](https://seung-hun-lee.github.io/)<br>Seunghun Lee · entry links to preprint · [PDF](../arXiv-2026/papers/R260934853.pdf) · [Code](../arXiv-2026/checks/R260934853.py) |
| II | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](../arXiv-2026/reports/R260934971.md)<br>2609.34971v2 | Page 7 puts single-tool changes within 0.10 of native, but Table 8 includes two drops of 0.23 | [Author statement](https://cartus.github.io/publications/)<br>Zhijiang Guo · entry links to preprint · [PDF](../arXiv-2026/papers/R260934971.pdf) · [Code](../arXiv-2026/checks/R260934971.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](../arXiv-2026/reports/R260937889.md)<br>2609.37889v1 | The six scores in Table 8’s default row cannot yield 70.67 | [Author statement](https://www.lamda.nju.edu.cn/zhoudw/publication.html)<br>Da-Wei Zhou · entry links to preprint · [PDF](../arXiv-2026/papers/R260937889.pdf) · [Code](../arXiv-2026/checks/R260937889.py) |
| II | [Disentangling Self-Distillation: Measuring and Modeling Acquisition and Retention](../arXiv-2026/reports/R260939494.md)<br>2609.39494v2 | The five rates in Table 3a omit the upper endpoint used in the discussion of Figure 2a | [Author statement](https://fr.linkedin.com/in/luiszuin/fr)<br>Luis Henrique Zuin · Indexed announcement with a link to the preprint, no version specified. No stable post URL · [PDF](../arXiv-2026/papers/R260939494.pdf) · [Code](../arXiv-2026/checks/R260939494.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](../arXiv-2026/reports/R261006011.md)<br>2610.06011v1 | Table 5 shows acceptance gains on six and five datasets, one more than stated in each case | [Author statement](https://tonyckc.github.io/)<br>Kecheng Chen · entry links to preprint · [PDF](../arXiv-2026/papers/R261006011.pdf) · [Code](../arXiv-2026/checks/R261006011.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](../arXiv-2026/reports/R261020538.md)<br>2610.20538v1 | Three baseline scores differ across tables, and the HTML discussion names two leaders | [Author statement](https://qiushisun.github.io/)<br>Qiushi Sun · entry links to preprint · [PDF](../arXiv-2026/papers/R261020538.pdf) · [Code](../arXiv-2026/checks/R261020538.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](../arXiv-2026/reports/R261107976.md)<br>2611.07976v2 | Five baseline rates in Table 1 cannot be rounded from the stated single-run question counts | [Author statement](https://wangyaqing.github.io/publications/)<br>Yaqing Wang · matching title and full byline, no preprint version specified · [PDF](../arXiv-2026/papers/R261107976.pdf) · [Code](../arXiv-2026/checks/R261107976.py) |
| II | [LegoReview: Scaling Code Review Data with Verification from Pull Request Histories](../arXiv-2026/reports/R261200862.md)<br>2612.00862v1 | Table 9 implies a high-priority share of 30.8%, compared with 32.4% in the text | [Author statement](https://elvin-yiming-du.github.io/)<br>Coauthor’s website, 22 December 2026 · [PDF](../arXiv-2026/papers/R261200862.pdf) · [Code](../arXiv-2026/checks/R261200862.py) |
| II | [From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](../arXiv-2026/reports/R261216865.md)<br>2612.16865v1 | Table 26 counts pairs in different units across two rows | [Author statement](https://github.com/fdabench/FDABench2/blob/c1f867503c7ed7d97129d2ea46a06a33848bd4f0/README.md#L22)<br>Author announcement · [PDF](../arXiv-2026/papers/R261216865.pdf) · [Code](../arXiv-2026/checks/R261216865.py) |
| III | [Spatial Grafting: Grounding 3D Features for Flow-Matching Robot Policies](../arXiv-2026/reports/R260935249.md)<br>2609.35249v1 | Table VIII omits the promised per-task results for Spatial Forcing | [Author statement](https://github.com/markli1hoshipu/markli1hoshipu/blob/2c9108d71ca40f640c05bc9048552998c381fdd5/README.md)<br>Zhiyuan Li · entry links to preprint · [PDF](../arXiv-2026/papers/R260935249.pdf) · [Code](../arXiv-2026/checks/R260935249.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](../arXiv-2026/reports/R261024791.md)<br>2610.24791v3 | The two ablation discussions classify audio quality (AQ) differently | [Author statement](https://github.com/HKUST-LongGroup/uniavc-model/blob/85cad75e449a3d1fd5837ce3a7a4d9d9b993ddc4/README.md#L22)<br>Author announcement · [PDF](../arXiv-2026/papers/R261024791.pdf) · [Code](../arXiv-2026/checks/R261024791.py) |
| III | [ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents](../arXiv-2026/reports/R261203336.md)<br>2612.03336v1 | SWE-rebench and SWE-smith are dated 2026 in the references, but both proceedings entries give 2025 | [Author statement](https://chaofantao.top/)<br>Chaofan Tao · entry links to preprint · [PDF](../arXiv-2026/papers/R261203336.pdf) · [Code](../arXiv-2026/checks/R261203336.py) |
| II | [OpenSIR: Open-Ended Self-Improving Reasoner](../arXiv-2025/reports/R251100602.md)<br>2511.00602v4 | The three validity rates in Table 3 are incompatible with counts over 300 problems per variant | [Author statement](https://kwanwaichung.github.io/)<br>Wai-Chung Kwan · entry links to preprint · [PDF](../arXiv-2025/papers/R251100602.pdf) · [Code](../arXiv-2025/checks/R251100602.py) |
