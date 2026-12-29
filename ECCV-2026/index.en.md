# ECCV 2026 · Review of Huawei-affiliated papers

[中文索引](README.md)　·　[Repository](../README.md)　·　[Verification](VERIFY.md)　·　[Bilingual data](confirmed.csv)　·　[Sources and hashes](sources.csv)

This release contains **35 papers**. Each lists a Huawei affiliation in the byline and has at least one issue verifiable from the supplied evidence. Each paper counts once at its highest supported tier.

The findings concern specific published statements. They do not establish intent or misconduct. Screening continues. The included count cannot estimate a venue-wide or institution-wide issue rate.

| Tier | Papers |
|---|---:|
| I · A main claim needs revision or qualification | 1 |
| II · Local substantive issue | 27 |
| III · Label, citation or typographical issue | 7 |

## I · A main claim needs revision or qualification

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| E062 | [Gradient sparsity regularization for training unlearning-compatible models](reports/E062.md) | Applying the stated definition reverses eight comparisons and breaks the all-baselines claim in Table 1 | [PDF](papers/E062.pdf) · [Code](checks/E062.py) |

## II · Local substantive issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| E002 | [RiO-DETR: DETR for Real-time Oriented Object Detection](reports/E002.md) | Two AP50 entries in Table 1 disagree with the 15 class scores | [PDF](papers/E002.pdf) · [Code](checks/E002.py) |
| E006 | [BATQuant: Outlier-Resilient MXFP4 Quantization via Learnable Block-wise Optimization](reports/E006.md) | Three averages in Table 3 fall outside the rounding range of the five-task means | [PDF](papers/E006.pdf) · [Code](checks/E006.py) |
| E008 | [EquiSteer: Cross-Attention Steering Towards a Fairer Text-Guided Image Generation](reports/E008.md) | The TEI average deviation in Table 1 disagrees with the eight profession ratios | [PDF](papers/E008.pdf) · [Code](checks/E008.py) |
| E009 | [Fourier Compressor: Frequency-Domain Visual Token Compression for Vision-Language Models](reports/E009.md) | Equation (13) omits the frequency-dependent normalization in Eq. (2) | [PDF](papers/E009.pdf) · [Code](checks/E009.py) |
| E011 | [GuideMe: Multi-Domain Task Guidance and Intervention in Streaming Video](reports/E011.md) | The four Doubao-Seed-1.8 outcomes in Table 2 sum to 93.9% | [PDF](papers/E011.pdf) · [Code](checks/E011.py) |
| E017 | [Unlocking Complex Image Editing via Natively Interleaved Visual Textual CoT with Deep Confidence Reasoning](reports/E017.md) | Figure 5 plots time while the text interprets the axis as output token count | [PDF](papers/E017.pdf) · [Code](checks/E017.py) |
| E025 | [RUTaL: Residual Upcycling with Task Ladder for Efficient Multi-Task Learning](reports/E025.md) | The multi-task full fine-tuning gain in Table 1 disagrees with the four task scores | [PDF](papers/E025.pdf) · [Code](checks/E025.py) |
| E028 | [DARL: Efficient Document-to-Markup Generation via Look-Ahead Diffusion Trajectory Sampling](reports/E028.md) | DARL leads the cited autoregressive baseline in three of eight Table 2 categories | [PDF](papers/E028.pdf) · [Code](checks/E028.py) |
| E035 | [Stabilizing Ultra-Low-Bit Quantization of Multimodal LLMs via Global Bit Allocation](reports/E035.md) | Table 3 reverses the two baseline averages and affects the claimed 15.5 gain | [PDF](papers/E035.pdf) · [Code](checks/E035.py) |
| E036 | [TRINITY: A Multi-Perspective Benchmark for Personal-Style Video Highlight Detection](reports/E036.md) | The D2 averages in Table 5 disagree with the three perspective scores | [PDF](papers/E036.pdf) · [Code](checks/E036.py) |
| E047 | [S-VAM: Shortcut Video-Action Model by Self-Distilling Geometric and Semantic Foresight](reports/E047.md) | Five MetaWorld baseline averages do not reconcile with the 50 tasks in Table 2 | [PDF](papers/E047.pdf) · [Code](checks/E047.py) |
| E048 | [Unified Panoramic–Gaussian Representation for Monocular 4D Scene Synthesis](reports/E048.md) | Panoramic expansion closes about one third of the uPSNR gap | [PDF](papers/E048.pdf) · [Code](checks/E048.py) |
| E049 | [Global-Local Dual Perception for MLLMs in High-Resolution Text-Rich Image Translation](reports/E049.md) | The COMET average gap exceeds all component gaps, and Table 3 does not support a 141.0% gain | [PDF](papers/E049.pdf) · [Code](checks/E049.py) |
| E050 | [SyncLoop: A Multimodal Dual-Loop Framework for Self-Improving Mathematical Reasoning](reports/E050.md) | The second-round result from the initial model beats both warm starts, reversing the text’s comparison | [PDF](papers/E050.pdf) · [Code](checks/E050.py) |
| E051 | [Bridging Visual Representation and Reinforcement Learning from Verifiable Rewards in Large Vision-Language Models](reports/E051.md) | Figure 7 and the text give opposite directions for the change in time per step | [PDF](papers/E051.pdf) · [Code](checks/E051.py) |
| E055 | [DreamCAD: Scaling Multi-modal CAD Generation using Differentiable Parametric Surfaces](reports/E055.md) | Two Chamfer distance reductions in the results differ from Table 2 | [PDF](papers/E055.pdf) · [Code](checks/E055.py) |
| E057 | [SA-ResGS: Self-Augmented Residual 3D Gaussian Splatting for Next Best View Selection](reports/E057.md) | The text and Figure 7 assign different view-selection rules to the same AUSE result | [PDF](papers/E057.pdf) · [Code](checks/E057.py) |
| E059 | [PASTEL: Panoramic Alignment for Monocular 4D Scene Reconstruction](reports/E059.md) | PASTEL trails USPLAT4D on full-image SSIM in Table 1 | [PDF](papers/E059.pdf) · [Code](checks/E059.py) |
| E065 | [LatSearch: Latent Reward-Guided Search for Faster Inference-Time Scaling in Video Diffusion](reports/E065.md) | The 0.42-point difference in Table 4 tracks preference loss, although the text credits the search strategy | [PDF](papers/E065.pdf) · [Code](checks/E065.py) |
| E068 | [Color Pass-Through via Camera-Display Coupling](reports/E068.md) | The dimensions of the color correction conflict with matrix products in Eqs. (2), (9) and (11) | [PDF](papers/E068.pdf) · [Code](checks/E068.py) |
| E071 | [AnE: Pushing the Reasoning Frontier of Multimodal LLMs via Anchor Evolution](reports/E071.md) | The MathVision result highlighted in the introduction ranks second in Table 1 | [PDF](papers/E071.pdf) · [Code](checks/E071.py) |
| E073 | [Illuminating Unified Multimodal Model for Free-form Interleaved Text-Image Generation](reports/E073.md) | Table 1 puts the CoMM-Minigpt-5 average under Style Transfer and shifts the task scores | [PDF](papers/E073.pdf) · [Code](checks/E073.py) |
| E075 | [EchoVLA: Robotic Vision-Language-Action Model with Synergistic Declarative Memory for Mobile Manipulation](reports/E075.md) | The 0.03 success rate in Table 5 cannot come from 20 binary trials | [PDF](papers/E075.pdf) · [Code](checks/E075.py) |
| E078 | [SRUM: Fine-Grained Self-Rewarding for Unified Multimodal Models](reports/E078.md) | The 3D Spatial score trails the table leader, and the abstract’s overall comparison spans two modes | [PDF](papers/E078.pdf) · [Code](checks/E078.py) |
| E079 | [Cross-Resolution Distribution Matching for Diffusion Distillation](reports/E079.md) | The YOSO average in Table 1 disagrees with its four HPS scores | [PDF](papers/E079.pdf) · [Code](checks/E079.py) |
| E081 | [LESV: Language Embedded Sparse Voxel Fusion for Open-Vocabulary 3D Scene Understanding](reports/E081.md) | The ramen mIoU pair differs from Table 2, and the 19-class margin depends on the comparator | [PDF](papers/E081.pdf) · [Code](checks/E081.py) |
| EX2349 | [Confidence-Based Mesh Extraction from 3D Gaussians](reports/EX2349.md) | RaDe-GS leads on one of the six ScanNet++ scenes | [PDF](papers/EX2349.pdf) · [Code](checks/EX2349.py) |

## III · Label, citation or typographical issue

| ID | Paper and review | Verified finding | Files |
|---|---|---|---|
| E004 | [Control-DINO: Feature Space Conditioning for Controllable Image-to-Video Diffusion](reports/E004.md) | Table 3 does not show the guidance-scale comparison cited in the discussion | [PDF](papers/E004.pdf) · [Code](checks/E004.py) |
| E043 | [X-Stream: Exploring MLLMs as Multiplexers for Multi-Stream Understanding](reports/E043.md) | Cross-references for model capabilities, stream count and audio point to the wrong displays | [PDF](papers/E043.pdf) · [Code](checks/E043.py) |
| E053 | [TriMotion: Modality-Agnostic Camera Control for Video Generation](reports/E053.md) | Table 1 links CamCloneMaster to a different paper in its video-to-video block | [PDF](papers/E053.pdf) · [Code](checks/E053.py) |
| E066 | [CORE-V: Chain-Of-thought REasoning for Image Editing with Visual Interaction](reports/E066.md) | A question mark remains in the Depth Pro citation | [PDF](papers/E066.pdf) · [Code](checks/E066.py) |
| E072 | [Your Data Manifold is Secretly a Reward Model: Shell-LCC for Text-to-Video Generation](reports/E072.md) | The reconstruction-only result is one row above the cited bottom row of Table 1 | [PDF](papers/E072.pdf) · [Code](checks/E072.py) |
| E074 | [InstanceControl: Controllable Complex Image Generation without Instance Labeling](reports/E074.md) | Two comparison tables refer readers to CreatiDesign for CreatiLayout | [PDF](papers/E074.pdf) · [Code](checks/E074.py) |
| E080 | [SEM-ROVER: Semantic Voxel-Guided Diffusion for Large-Scale Driving Scene Generation](reports/E080.md) | GEN3C, Waymo and PandaSet citations differ from publication records | [PDF](papers/E080.pdf) · [Code](checks/E080.py) |
