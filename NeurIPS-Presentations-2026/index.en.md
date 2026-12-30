# NeurIPS 2026 posters and presentation slides

[Home](../README.md) · [中文](README.md) · [Download CSV](presentations.csv) · [Offline checks](verify.py)

Four posters and one slide deck in the conference archive list Huawei affiliations and have verifiable issues. Three have local discrepancies in statistics or comparisons. The other two have incorrect labels or citation numbers. Only items with findings appear here. We review these materials separately from the papers and exclude them from paper counts. The findings do not establish author intent.

| Presentation | Tier | Finding and report | Original and checks |
|---|---|---|---|
| PEARL: Solver-in-the-Loop Interactive Optimization Modeling from Natural Language | II | [Two low SIRL macro averages change the margin over the 32B baseline](H75A57A94DC4809/README.en.md) | [Poster](H75A57A94DC4809/original.png) · [Source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152032.png) · [Code](H75A57A94DC4809/check.py) |
| S²MoE: Shared-Subspace Mixture of Sparse Experts for Model Merging | II | [Shared column weights cannot reproduce 0.391 for Weight Avg in Table 2](H6F5E2C9F786469/README.en.md) | [Poster](H6F5E2C9F786469/original.png) · [Source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152479.png) · [Code](H6F5E2C9F786469/check.py) |
| WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis | II | [The 15 WorldCoder-Core shares total 92.3%](H163182DEEFBAF9/README.en.md) | [Poster](H163182DEEFBAF9/original.png) · [Source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/139687.png) · [Code](H163182DEEFBAF9/check.py) |
| G²TR: Generation-Guided Visual Token Reduction for Separate-Encoder Unified Multimodal Models | III | [The same five methods have citation numbers one apart across the poster](H00B5A5BD38E728/README.en.md) | [Poster](H00B5A5BD38E728/original.png) · [Source](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/155624.png) · [Code](H00B5A5BD38E728/check.py) |
| TurboVGGT: Fast Visual Geometry Reconstruction with Adaptive Alternating Attention | III | [Slide 6 labels depth estimation as camera pose estimation](H6A25693451891C/README.en.md) | [Slides](H6A25693451891C/original.pdf) · [Source](https://neurips.cc/media/neurips-2026/Slides/151960.pdf) · [Code](H6A25693451891C/check.py) |

## How to check the evidence

Run `python -B verify.py` here with Python 3.10 or later, Pillow and PyMuPDF. The script checks file hashes, then runs each review against its source. Poster checks compare the crops with the original pixels and recalculate the reported values. Compare the manually transcribed inputs with the images in each report. The slide review also includes the [author manuscript](H6A25693451891C/reference.pdf) used for comparison.

Tier II means a local substantive issue. Tier III covers wording, citation or label errors. Each report explains the scope of the finding. All checks run offline without a model.
