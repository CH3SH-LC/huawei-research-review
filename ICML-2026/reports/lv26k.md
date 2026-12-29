[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# Knowing the Unknown: Interpretable Open-World Object Detection via Concept Decomposition Model

ICML 2026 · lv26k · [PMLR 306, pp. 83692-83705](https://proceedings.mlr.press/v306/lv26k.html) · [完整定稿 / Full paper](../papers/lv26k.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/lv26k/lv26k.pdf) · [ICML](https://icml.cc/virtual/2026/poster/64898) · [OpenReview](https://openreview.net/forum?id=Ilt2BnENrR)

**首页署名 / Affiliation, p. 1**　Di Xu 2 → 2 Huawei, China

**PDF 页序 / PDF pages**　[p. 1](../papers/lv26k.pdf#page=1) · [p. 12](../papers/lv26k.pdf#page=12) · [p. 13](../papers/lv26k.pdf#page=13)

<a id="zh"></a>

## 表 5 中五项基线 mAP 与同一行 20 类 AP 的均值不符

**二级 · 局部的计算、对照、定义或复现问题**

第 12 页表 5 在 PASCAL VOC 2007 上列出 20 类 AP 和总体 mAP。按类别等权复算，15+5 设置下 OW-DETR、CAT、OrthogonalDet 的均值分别是 69.115、71.515、71.870，表中为 69.4、72.2、72.6。19+1 设置下 OW-DETR、CAT 的均值是 69.775、73.695，表中为 70.2、73.8。这五行各项均显示到一位小数。即使原始 AP 和最后的 mAP 都先后四舍五入，差距也至多为 0.10。五处实际差距为 0.285、0.685、0.730、0.425、0.105。

[Gupta 等原论文表 2](https://openaccess.thecvf.com/content/CVPR2022/papers/Gupta_OW-DETR_Open-World_Detection_Transformer_CVPR_2022_paper.pdf)已列出这两行相同的 OW-DETR 数值，不能把差异的起因归给本文。其余三行也只判断表内数值不一致，不判定哪一格应改。按同一方法复算，IPOW 与 CROWD 的三组均值均与其公布值相容。第 13 页声称 IPOW 领先 CROWD 的方向和按已公布 mAP 得出的差值不受上述问题影响。 另见首页单位 1 的校名将 University 误排为 Unviersity，可对照[校方英文官网](https://en.nwpu.edu.cn/)。

<a id="en"></a>

## Five baseline mAP entries in Table 5 disagree with the means of their 20 class APs

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Table 5 on p. 12 gives AP for 20 PASCAL VOC 2007 categories and the overall mAP. In the 15+5 setting the unweighted means for OW-DETR, CAT and OrthogonalDet are 69.115, 71.515 and 71.870. The table gives 69.4, 72.2 and 72.6. In the 19+1 setting OW-DETR and CAT average 69.775 and 73.695, against 70.2 and 73.8. All entries in these rows use one decimal place. Rounding both the APs and the final mean to the nearest tenth allows at most 0.10 discrepancy. The observed gaps are 0.285, 0.685, 0.730, 0.425 and 0.105.

[Table 2 in Gupta et al.](https://openaccess.thecvf.com/content/CVPR2022/papers/Gupta_OW-DETR_Open-World_Detection_Transformer_CVPR_2022_paper.pdf) already gives the same two OW-DETR rows. The discrepancies cannot be attributed to this paper. For the other three rows the check establishes internal inconsistency without identifying the cell to change. All three IPOW and CROWD means are compatible with the published values. The lead of IPOW over CROWD on p. 13 and the margins calculated from their displayed mAPs are unaffected. Separately, affiliation 1 on p. 1 prints Unviersity for University, as seen by comparison with the [university’s English website](https://en.nwpu.edu.cn/).

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_lv26k`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_lv26k` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py lv26k
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `1e048a490101aeb1edabb45e38426742df96572bbe1aac545daff47aa4306f87`
