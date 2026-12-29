[Index](../index.en.md) · [中文](u4sfTcn6Tx.zh.md) · Tier 2

# The 5.16× peak throughput at 128K belongs to full Mamba2. The best hybrid reaches 2.62×

**When Perplexity Lies: Generation-Focused Distillation of Hybrid Sequence Models**

Juan Gabriel Kostelec, Qinghai Guo

[TMLR](https://openreview.net/forum?id=u4sfTcn6Tx) · [Full text](../papers/u4sfTcn6Tx.pdf) · [Author copy](https://arxiv.org/pdf/2603.26556v3) · [Python](../checks/u4sfTcn6Tx.py)

## Affiliation and source

Page 1 lists Juan Gabriel Kostelec at Huawei Switzerland and Qinghai Guo at ACS Lab, Huawei Technologies. The inspected arXiv 2603.26556v3 carries the September 2026 TMLR header.

## Where to look

Section 5.3.1 on p. 11 credits hybrids with up to five times the teacher’s peak throughput at 128K and points to Appendix P. Compare Figure 8 and the paragraph below on p. 34 with the architecture definitions in Table 24 on p. 35. See also Table 6 and the text below it on p. 20.

## Calculation

Figure 8 sweeps batch sizes to measure peak throughput. Reading the rightmost group at 128K in legend order gives full attention 1.00, full Mamba2 5.16, full KDA 3.44, hybrid Mamba2 2.62 and hybrid KDA 2.21. Table 24 distinguishes hybrids retaining seven attention layers from pure variants. Separately, Table 6 dimensions give 440,401,920 main matrix parameters over 28 layers using Q/K/V/O projections and a three-matrix gated MLP. Adding one tied embedding of 151,936×1,024 gives 595,984,384. The stated 596M fits a count including embeddings, though the text calls it non-embedding.

## Implications and limits

The hybrids still improve peak throughput, but the fivefold figure cannot describe the variants retaining attention. The parameter estimate assumes the standard gated architecture and omits small normalization terms. This check used no model weights or hardware measurements and makes no revision to the quality evaluations.

## Page excerpts

[p. 1](../papers/u4sfTcn6Tx.pdf#page=1)

![p. 1](../evidence/u4sfTcn6Tx-p1.png)

[p. 11](../papers/u4sfTcn6Tx.pdf#page=11)

![p. 11](../evidence/u4sfTcn6Tx-p11.png)

[p. 34](../papers/u4sfTcn6Tx.pdf#page=34)

![p. 34](../evidence/u4sfTcn6Tx-p34.png)

[p. 35](../papers/u4sfTcn6Tx.pdf#page=35)

![p. 35](../evidence/u4sfTcn6Tx-p35.png)

[p. 20](../papers/u4sfTcn6Tx.pdf#page=20)

![p. 20](../evidence/u4sfTcn6Tx-p20.png)

SHA-256 · `b01b5b5de79e095f8d910b1beaf0b13e72f7a512469f1f91dae35470f6dc63a0`
