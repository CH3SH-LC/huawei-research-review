# ICML 2026 · Review of papers with Huawei affiliations

[中文索引](README.md) · [Offline search](index.html) · [Repository](../README.md) · [Verification](VERIFY.md) · [Findings](confirmed.csv) · [Discussions](discussions.csv) · [Sources](sources.csv)

Reviewed 2026-12-29. **78 papers with findings** and **2 separate academic discussions** refer to the final papers in [PMLR volume 306](https://proceedings.mlr.press/v306/). Open a finding to see the bilingual report, author–affiliation match, cited pages, evidence and limits. This directory contains 80 complete PDFs totaling 1,893 pages. For u65 the finding covers only the last sentence of the Table 1 caption on p. 6.

Tier 1 covers counterexamples to theorems or lemmas (223, 489, 995) and a gap in a lower-bound argument (379). Reports 370 and 371 respond to hypotheses explicitly left open by the authors. Neither counts as a finding or receives a tier. An error in a proof or a conjecture does not determine the outcome of an experiment. No inference of misconduct is made.

[Tier 1 · 4](#tier1) · [Tier 2 · 64](#tier2) · [Tier 3 · 10](#tier3) · [Academic discussions · 2](#discussion) · [Criteria](#criteria)

<a id="tier1"></a>

## Tier 1 · Main theoretical claim or proof requires qualification

| ID | Paper and report | Source |
|---:|---|---|
| 223 | **[Two paths with different curvatures refute the necessity claim in FlatLand](reports/223.md#en)**<br>FlatLand: Personalized Graph Federated Learning via Tailored Lorentz Space | [PDF](papers/223.pdf) |
| 379 | **[The sparse-attention proof needs restrictions on block selection and size](reports/379.md#en)**<br>A Provable Expressiveness Hierarchy in Hybrid Linear-Full Attention | [PDF](papers/379.pdf) |
| 489 | **[A non-equiangular matrix attains equality in LoRA Theorem 3.3](reports/489.md#en)**<br>Towards Understanding the Dynamics of Low-Rank Adaptation | [PDF](papers/489.pdf) |
| 995 | **[Both expected returns can rise while the ParetoPO batch objective falls](reports/995.md#en)**<br>Towards Pareto-Optimal Tool-Integrated Agents with Pareto Ranking Policy Optimization | [PDF](papers/995.pdf) |

<a id="tier2"></a>

## Tier 2 · Local calculation, comparison, definition or reproducibility issue

| ID | Paper and report | Source |
|---:|---|---|
| 35 | **[VELR Table 2 marks a 1.87-point image-quality drop as a 0.53-point gain](reports/35.md#en)**<br>VELR: Efficient Video Reward Feedback via Ensemble Latent Reward Models | [PDF](papers/35.pdf) |
| 142 | **[D-ARL contradicts itself on importance sampling in ARLHF](reports/142.md#en)**<br>D-ARL: A Distribution-Matched Asynchronous Reinforcement Learning Framework for Language Reasoning | [PDF](papers/142.pdf) |
| 143 | **[Eight entries in CUSUM’s timing table match another model](reports/143.md#en)**<br>Unveiling the Entropy Dynamics of Chain-of-Thought Reasoning | [PDF](papers/143.pdf) |
| 144 | **[E²-LoRA trails MOS on both CUB-200 accuracy measures](reports/144.md#en)**<br>Energy-Structured Low-Rank Adaptation for Continual Learning | [PDF](papers/144.pdf) |
| 147 | **[POET-X understates memory savings at sequence length 16,384](reports/147.md#en)**<br>POET-X: Memory-efficient LLM Training by Scaling Orthogonal Transformation | [PDF](papers/147.pdf) |
| 151 | **[MIPLIB-NL’s published maxima cannot support a size above ten million](reports/151.md#en)**<br>Constructing Industrial-Scale Optimization Modeling Benchmark | [PDF](papers/151.pdf) |
| 152 | **[RePack trails PixelDiT in FID at 64 epochs and ties it at 80](reports/152.md#en)**<br>RePack then Refine: Efficient Diffusion Transformers with Vision Foundation Models | [PDF](papers/152.pdf) |
| 156 | **[SINQ Table 7 mixes average and total token changes](reports/156.md#en)**<br>SINQ: Sinkhorn-Normalized Quantization for Calibration-Free Low-Precision LLM Weights | [PDF](papers/156.pdf) |
| 157 | **[All five averages in CCD Table 5 duplicate the MBPP column](reports/157.md#en)**<br>Beyond Confidence: Adaptive and Coherent Decoding for Diffusion Language Models | [PDF](papers/157.pdf) |
| 158 | **[HeadNorm’s eight-process example fails its training script’s divisibility check](reports/158.md#en)**<br>The Structural Origin of Attention Sink: Variance Discrepancy, Super Neurons, and Dimension Disparity | [PDF](papers/158.pdf) |
| 161 | **[TuneAhead’s bucket accuracies contradict the grouping rule and 370 runs cannot yield Table 1](reports/161.md#en)**<br>TuneAhead: Predicting Fine-tuning Performance Before Full Training Begins | [PDF](papers/161.pdf) |
| 163 | **[Extra-CoT’s 249 human votes imply 99.6% preference](reports/163.md#en)**<br>Towards Efficient Large Language Reasoning Models via Extreme-Ratio Chain-of-Thought Compression | [PDF](papers/163.pdf) |
| 164 | **[Two DiNa-LRM backbone sizes differ from the developers’ specifications](reports/164.md#en)**<br>Beyond VLM-Based Rewards: Diffusion-Native Latent Reward Modeling | [PDF](papers/164.pdf) |
| 165 | **[HetDP selects 10 + 6 layers from Table 10 but 8 + 8 from its code example](reports/165.md#en)**<br>Rethinking Depth Pruning for Vision Transformers: A Heterogeneity-Aware Perspective | [PDF](papers/165.pdf) |
| 166 | **[The introduction overstates two Bridge gains by 0.6 and 0.5 percentage points](reports/166.md#en)**<br>Discrete Diffusion VLA: Bringing Discrete Diffusion to Action Decoding in Vision-Language-Action Policies | [PDF](papers/166.pdf) |
| 170 | **[HPO Lemma 3.1 needs additional conditions for its variance identity](reports/170.md#en)**<br>From Outcomes to Actions: Leveraging Hindsight for Long-Horizon Language Agent Training | [PDF](papers/170.pdf) |
| 171 | **[Only four tasks overlap in R2VPO’s two ten-task figures](reports/171.md#en)**<br>Ratio-Variance Regularized Policy Optimization | [PDF](papers/171.pdf) |
| 172 | **[Opt-Verifier’s printed warehouse constraints make the example infeasible](reports/172.md#en)**<br>Opt-Verifier: Unleashing the Power of LLMs for Optimization Modeling via Dual-Side Verification | [PDF](papers/172.pdf) |
| 189 | **[WarmServe Eq. (2) weights the oldest error 512 times as heavily as the newest](reports/189.md#en)**<br>WarmServe: Enabling One-for-Many GPU Prewarming for Multi-LLM Serving | [PDF](papers/189.pdf) |
| 190 | **[DC-Leap’s 128-window ablation gives two speed and accuracy pairs](reports/190.md#en)**<br>DC-Leap: Training-Free Acceleration of dLLMs via Draft-Guided Contiguous Leaping Decoding | [PDF](papers/190.pdf) |
| 197 | **[Six averages in EchoRL Table 1 rule out a common set of task weights](reports/197.md#en)**<br>EchoRL: Reinforcement Learning via Rollout Echoing | [PDF](papers/197.pdf) |
| 209 | **[Two defaults are given for the CKA regularization weight](reports/209.md#en)**<br>Efficient Bilevel Optimization for CKA-Guided MoE Upcycling | [PDF](papers/209.pdf) |
| 222 | **[The stated rank-16 configuration does not reproduce Select to Think’s trainable counts](reports/222.md#en)**<br>Select to Think: Unlocking SLM Potential with Local Sufficiency | [PDF](papers/222.pdf) |
| 224 | **[TimeRCD’s end-to-end timing tables differ by 29.58 ms at 10,000 steps](reports/224.md#en)**<br>Towards Foundation Models for Zero-Shot Time Series Anomaly Detection: Leveraging Synthetic Data and Relative Context Discrepancy | [PDF](papers/224.pdf) |
| 225 | **[ReMoE Table 6 shows a 1.22-point HumanEval gain for CE-only](reports/225.md#en)**<br>ReMoE: Boosting Expert Reuse through Router Fine-Tuning in Memory-Constrained MoE LLM Inference | [PDF](papers/225.pdf) |
| 256 | **[Table 5 overstates Hista’s 0.5B average gain by 0.2 points](reports/256.md#en)**<br>Hista and Numca: Estimate State Value Effectively for Large Language Model Reinforcement Learning | [PDF](papers/256.pdf) |
| 258 | **[CSD’s 173 steps imply a step ratio of about 3.33×](reports/258.md#en)**<br>CSD: Content-aware Speculative Decoding for Efficient Image Generation | [PDF](papers/258.pdf) |
| 260 | **[DramaSR-LRM gives two baseline accuracies for Lost](reports/260.md#en)**<br>Reasoning LLM Improves Speaker Recognition in Long-form TV Dramas | [PDF](papers/260.pdf) |
| 262 | **[MidSteer’s two judges reverse the baseline order for Dog → Cat](reports/262.md#en)**<br>MidSteer: Optimal Affine Framework for Steering Generative Models | [PDF](papers/262.pdf) |
| 274 | **[All three short-sequence comparisons reverse under AGoQ’s stated throughput unit](reports/274.md#en)**<br>AGoQ: Activation and Gradient Quantization for Memory-Efficient Distributed Training of LLMs | [PDF](papers/274.pdf) |
| 301 | **[The gain without E-SCOT’s span constraint is 0.83 points](reports/301.md#en)**<br>Entropy-aware Span-Constrained Optimal Transport for Robust Cross-Tokenizer Knowledge Distillation | [PDF](papers/301.pdf) |
| 311 | **[Two PhyScene3D means err in opposite directions](reports/311.md#en)**<br>PhyScene3D: Physically Consistent Interactive 3D Tabletop Scene Generation | [PDF](papers/311.pdf) |
| 312 | **[The BitNet 3B OBQA entry differs from its source by 34.9 points](reports/312.md#en)**<br>Rethinking 1-bit Optimization Leveraging Pre-trained Large Language Models | [PDF](papers/312.pdf) |
| 320 | **[RSIR reports the Yelp Recall@20 gain as a Recall@10 gain](reports/320.md#en)**<br>Can Recommender Systems Teach Themselves? A Recursive Self-Improving Framework with Fidelity Control | [PDF](papers/320.pdf) |
| 323 | **[CDKA gains 7.38 points over KronA on HumanEval](reports/323.md#en)**<br>Diving into Kronecker Adapters: Component Design Matters | [PDF](papers/323.pdf) |
| 324 | **[LearniBridge’s 0.8308 ImageReward corresponds to a 6.17× speedup](reports/324.md#en)**<br>LearniBridge: Learnable Calibration of Feature Caching for Diffusion Models Acceleration | [PDF](papers/324.pdf) |
| 334 | **[The three Self-CriTeach training counts fall two examples short](reports/334.md#en)**<br>Self-CriTeach: LLM Self-Teaching and Self-Critiquing for Improving Robotic Planning via Automated Domain Generation | [PDF](papers/334.pdf) |
| 366 | **[No common weighting of the six metric ranks reproduces ViewMask’s table](reports/366.md#en)**<br>ViewMask-1-to-3: Multi-View Consistent Image Generation via Multimodal Discrete Diffusion Models | [PDF](papers/366.pdf) |
| 372 | **[A pair of UniRTL area metrics cannot come from one prediction set under the stated formulas](reports/372.md#en)**<br>UniRTL: Unifying Code and Graph for Robust RTL Representation Learning | [PDF](papers/372.pdf) |
| 378 | **[OmniFit gives two defaults and two accuracy pairs on one page](reports/378.md#en)**<br>OmniFit: Bridging Modalities via Layer-Adaptive Token Compression for Omnimodal Large Language Models | [PDF](papers/378.pdf) |
| 411 | **[ForceForget’s Van Gogh score falls below the formula’s rounding range](reports/411.md#en)**<br>ForceForget: Reinforcement Concept Removal for Enhancing Safety in Text-to-Image Models | [PDF](papers/411.pdf) |
| 414 | **[Three SAC-Opt gains disagree with the baselines displayed in Table 5](reports/414.md#en)**<br>SAC-Opt: Semantic Anchors for Iterative Correction in Optimization Modeling | [PDF](papers/414.pdf) |
| 417 | **[StructRTL assigns 8.17% to two node counts that differ by 43,032](reports/417.md#en)**<br>Beyond Tokens: Enhancing RTL Quality Estimation via Structural Graph Learning | [PDF](papers/417.pdf) |
| 441 | **[The exponent printed for D₃ gives a nonintegrable density](reports/441.md#en)**<br>Optimal Self-Consistency for Efficient Reasoning with Large Language Models | [PDF](papers/441.pdf) |
| 453 | **[The comparator named in MA-RAG Table 14’s discussion is not the top baseline on either task](reports/453.md#en)**<br>From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic RAG | [PDF](papers/453.pdf) |
| 477 | **[DyCon’s appendix OLS row matches the main Ridge row in all six entries](reports/477.md#en)**<br>DyCon: Dynamic Reasoning Control via Evolving Difficulty Modeling | [PDF](papers/477.pdf) |
| 478 | **[VCG-Bench’s zero-score rule cannot reproduce two CodeXQA entries](reports/478.md#en)**<br>VCG-Bench: Towards A Unified Visual-Centric Benchmark for Structured Generation and Editing | [PDF](papers/478.pdf) |
| 479 | **[Multi-Task GRPO gives training-set sizes differing by a factor of ten](reports/479.md#en)**<br>Multi-Task GRPO: Reliable LLM Reasoning Across Tasks | [PDF](papers/479.pdf) |
| 480 | **[Two Table 8 averages disagree with the eleven datasets](reports/480.md#en)**<br>Vision Transformer Finetuning Benefits from Non-Smooth Components | [PDF](papers/480.pdf) |
| 481 | **[Two Yi-6B retain accuracies differ by 37.4 points under the same labels](reports/481.md#en)**<br>Unlearning Isn’t Deletion: Investigating Reversibility of Machine Unlearning in LLMs | [PDF](papers/481.pdf) |
| 482 | **[NuTime ranks second on UEA-27 in Mantis Table 1](reports/482.md#en)**<br>Mantis: Lightweight Foundation Model for Time Series Classification | [PDF](papers/482.pdf) |
| 483 | **[Web research improves six of seven scores in Opt-Miner’s ablation](reports/483.md#en)**<br>Opt-Miner: Empowering Information-Seeking Agent with Tree-Guided Data Synthesis for Optimization Modeling | [PDF](papers/483.pdf) |
| 488 | **[Two Tent accuracies on CIFAR100C differ by 0.09 percentage points](reports/488.md#en)**<br>Zeroth-Order Forward-Only SNN Training Inspiring Neuromorphic On-Chip Learning | [PDF](papers/488.pdf) |
| 490 | **[ALER Eq. (55) equates optimal subspace projection with coordinate selection](reports/490.md#en)**<br>Adversarial Latent Embedding Repair for LLM Continual Learning | [PDF](papers/490.pdf) |
| 1063 | **[Equation (11) drops the conditional probabilities](reports/1063.md#en)**<br>Abductive Reasoning with Probabilistic Commonsense | [PDF](papers/1063.pdf) |
| 1065 | **[Figure 10 reverses the accuracy comparison between the recursion model and Transformer](reports/1065.md#en)**<br>One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models | [PDF](papers/1065.pdf) |
| u53 | **[Table 3 cannot come from one preference vote per person per clip](reports/u53.md#en)**<br>LiteVSR: Lightweight Adaptation of Frozen Diffusion Transformers for Video Super-Resolution | [PDF](papers/u53.pdf) |
| liu26eh | **[CondiQuant Eq. (1) applies the same multiplier twice and fails to recover an endpoint](reports/liu26eh.md#en)**<br>Condition Number Based Low-Bit Quantization for Image Super-Resolution | [PDF](papers/liu26eh.pdf) |
| lu26aj | **[Lemma B.3 applies a memorization result to a network without biases](reports/lu26aj.md#en)**<br>Contextual Rollout Bandits for Reinforcement Learning with Verifiable Rewards | [PDF](papers/lu26aj.pdf) |
| lv26k | **[Five baseline mAP entries in Table 5 disagree with the means of their 20 class APs](reports/lv26k.md#en)**<br>Knowing the Unknown: Interpretable Open-World Object Detection via Concept Decomposition Model | [PDF](papers/lv26k.pdf) |
| qiu26j | **[Proposition F.1 drops the support count and can reverse the winning answer](reports/qiu26j.md#en)**<br>HyPER: Bridging Exploration and Exploitation for Scalable LLM Reasoning with Hypothesis Path Expansion and Reduction | [PDF](papers/qiu26j.pdf) |
| wang26jn | **[Eight H200 GPUs do not match the stated 1,600 GB of VRAM](reports/wang26jn.md#en)**<br>DR-MMSearchAgent: Deepening Reasoning in Multimodal Search Agents | [PDF](papers/wang26jn.pdf) |
| wu26g | **[Two parameter reductions differ by 0.15 percentage points between Table 2 and the text](reports/wu26g.md#en)**<br>LSGQuant: Layer-Sensitivity Guided Quantization for One-Step Diffusion Real-World Video Super-Resolution | [PDF](papers/wu26g.pdf) |
| zhang26hm | **[VaSMP can exceed the parameter-weighted budget during integer allocation](reports/zhang26hm.md#en)**<br>Q-DiT4SR: Exploration of Detail-Preserving Diffusion Transformer Quantization for Real-World Image Super-Resolution | [PDF](papers/zhang26hm.pdf) |

<a id="tier3"></a>

## Tier 3 · Citation, labeling or typographical issue

| ID | Paper and report | Source |
|---:|---|---|
| 330 | **[Two different component counts are given for SAKE Figure 4](reports/330.md#en)**<br>Exploring More to Solve More: Boosting Diversity in Text Diffusion Models via Entropy-Based Guidance | [PDF](papers/330.pdf) |
| 368 | **[Caracal Table 3 labels the cited 340M protocol as 345M](reports/368.md#en)**<br>Caracal: Causal Architecture via Spectral Mixing | [PDF](papers/368.pdf) |
| 369 | **[StableDRL’s opening Sudoku chart labels the comparator 0.1 point above Table 1](reports/369.md#en)**<br>Stabilizing Reinforcement Learning for Diffusion Language Models | [PDF](papers/369.pdf) |
| 380 | **[The bibliography assigns the MHaluBench paper to ICLR](reports/380.md#en)**<br>MM-Snowball: Evaluating and Mitigating Hallucination Snowballing in Multimodal Multi-Turn Dialogue | [PDF](papers/380.pdf) |
| 1181 | **[TaRO’s two failure examples appear in Figure 7 rather than Figure 6(b)](reports/1181.md#en)**<br>Temporal-Aware Reasoning Optimization for Video Temporal Grounding | [PDF](papers/1181.pdf) |
| u12 | **[The angle range omits its maximum, and two AI2D resolution bins overlap](reports/u12.md#en)**<br>Circle-RoPE: Cone-like Decoupled Rotary Positional Embedding for Vision-Language Models | [PDF](papers/u12.pdf) |
| u65 | **[Table 1 gives two values for one width](reports/u65.md#en)**<br>Speculative Safety Honeypot: Toward Proactive Defense Against Multi-turn Agent Attacks | [PDF](papers/u65.pdf) |
| u109 | **[Figure 5 swaps entropy and response length in its caption](reports/u109.md#en)**<br>GXPO: Group Cross-Lingual Relative Policy Optimization for Code Generation | [PDF](papers/u109.pdf) |
| u111 | **[Two RULER budget reductions appear for the same accuracy target](reports/u111.md#en)**<br>TileSparse: Arithmetic-Intensity-Aware Sparse Attention for Compute-Bound LLM Decoding | [PDF](papers/u111.pdf) |
| xing26b | **[The first affiliation transposes i and v in University](reports/xing26b.md#en)**<br>Temporal-Emerged Prompting for Segment Anything in Multiframe Infrared Small Target Detection | [PDF](papers/xing26b.pdf) |

<a id="discussion"></a>

## Academic discussions · Open conjectures

| ID | Paper and discussion | Source |
|---:|---|---|
| 370 | **[Counterexamples to two global optimality hypotheses for FSQ](reports/370.md#en)**<br>Optimality of FSQ Tokens for Continuous Diffusion for Categorical Data with Application to Text-to-Speech | [PDF](papers/370.pdf) |
| 371 | **[The optimal values in Claim 4.1 can stay apart even for standard Gaussian data](reports/371.md#en)**<br>Characterization of Gaussian Universality Breakdown in High-Dimensional Empirical Risk Minimization | [PDF](papers/371.pdf) |

<a id="criteria"></a>

## Inclusion and grading

The starting list contained 118 unique records. Screening uses the [conference program](https://icml.cc/static/virtual/data/icml-2026-orals-posters.json) and [proceedings](https://proceedings.mlr.press/v306/). Only the paper’s own author–institution pairing supports inclusion. A conference registration, acknowledgement or internship on its own is insufficient. In 441 and 480 the byline names Noah’s Ark Lab. Those reports link separate evidence for the lab’s identity.

Each paper with a finding appears once, under its highest supported tier. Tier 1 affects the stated scope of a main theoretical claim. Tier 2 affects a specific result, bound, comparison or reproducibility instruction. Tier 3 concerns an identifiable citation, label or typesetting error. All tiers describe the particular passage identified. The list excludes unresolved suspicions and cannot be used to estimate a conference-wide error rate.

See [methods](VERIFY.md), [calculation code](checks.py), [external source hashes](upstream.csv) and [package hashes](SHA256SUMS.txt).
