[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# Condition Number Based Low-Bit Quantization for Image Super-Resolution

ICML 2026 · liu26eh · [PMLR 306, pp. 78724-78737](https://proceedings.mlr.press/v306/liu26eh.html) · [完整定稿 / Full paper](../papers/liu26eh.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/liu26eh/liu26eh.pdf) · [ICML](https://icml.cc/virtual/2026/poster/61744) · [OpenReview](https://openreview.net/forum?id=nIGsv6u4yU)

**首页署名 / Affiliation, p. 1**　Yong Guo 2 → 2 Huawei

**PDF 页序 / PDF pages**　[p. 1](../papers/liu26eh.pdf#page=1) · [p. 2](../papers/liu26eh.pdf#page=2) · [p. 3](../papers/liu26eh.pdf#page=3) · [p. 4](../papers/liu26eh.pdf#page=4)

<a id="zh"></a>

## CondiQuant 式（1）连续两次乘量化比例，无法还原区间端点

**二级 · 局部的计算、对照、定义或复现问题**

第 3 页式（1）取 s = (2ᴺ − 1)/(u − l)，先把 s(xc − l) 舍入为 xr，再以 s·xr + l 重建。取 N = 2，l = 0，u = x = 1，得到 s = 3、xr = 3、重建值 9，超出裁剪区间。若保留文中 s 的定义，最后一步应为 xr/s + l。作者的 [quant_arch.py 第 21–27 行](https://github.com/Kai-Liu001/CondiQuant/blob/cb9723bcd5dcaa1a1eb67c7dab42c60b4146c3c1/basicsr/archs/quant_arch.py#L21-L27)使用倒数作为步长，先除后乘，本例重建为 1。

另有两处矩阵符号需要校正。第 2 页观察 2 讨论 X 秩亏，第 3 页图 2 下文却用 W 秩亏推出 XW = XW′ 有无穷多个解。取 X 为二阶单位阵，W = diag(1,0)，解只有 W′ = W。需要的是 X 的零空间非平凡。第 4 页式（12）下文把 ΣW 写成 V 的奇异值组成的对角阵。正交 V 的奇异值都为 1，无法表示上例 W 的 1、0。式（13）又用回 W 的奇异值。这些是印刷表达的问题，不能据此判断出表时运行的版本或推翻表 3 的指标。

<a id="en"></a>

## CondiQuant Eq. (1) applies the same multiplier twice and fails to recover an endpoint

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Equation (1) on p. 3 defines s = (2ᴺ − 1)/(u − l), rounds s(xc − l) to xr and reconstructs s·xr + l. With N = 2, l = 0 and u = x = 1, this gives s = 3, xr = 3 and a reconstruction of 9 outside the clipping interval. Keeping the paper’s s requires xr/s + l at the last step. The authors’ [quant_arch.py, lines 21–27](https://github.com/Kai-Liu001/CondiQuant/blob/cb9723bcd5dcaa1a1eb67c7dab42c60b4146c3c1/basicsr/archs/quant_arch.py#L21-L27) uses the reciprocal step size, dividing before rounding and multiplying afterward. It restores 1 in this example.

Two matrix labels also matter. Observation 2 on p. 2 concerns rank deficiency of X. Below Figure 2 on p. 3, rank deficiency of W is said to yield infinitely many solutions to XW = XW′. With X the two-dimensional identity and W = diag(1,0), the only solution is W′ = W. A nontrivial nullspace of X is needed. Below Eq. (12) on p. 4, ΣW is defined using singular values of V. Orthogonal V has only unit singular values and cannot supply 1 and 0 for this W. Equation (13) returns to singular values of W. These issues concern the printed expressions. They do not identify the experimental code version or invalidate Table 3.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_liu26eh`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_liu26eh` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py liu26eh
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `0635d786f44ffb97cf2c869fbf16e16b0382f6d71d41a08e1e97dc6e00ab0b57`
