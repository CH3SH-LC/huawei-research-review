[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# LSGQuant: Layer-Sensitivity Guided Quantization for One-Step Diffusion Real-World Video Super-Resolution

ICML 2026 · wu26g · [PMLR 306, pp. 135691-135701](https://proceedings.mlr.press/v306/wu26g.html) · [完整定稿 / Full paper](../papers/wu26g.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26g/wu26g.pdf) · [ICML](https://icml.cc/virtual/2026/poster/62413) · [OpenReview](https://openreview.net/forum?id=gpgxDbpXmw)

**首页署名 / Affiliation, p. 1**　Yong Guo 2 → 2 Huawei

**PDF 页序 / PDF pages**　[p. 1](../papers/wu26g.pdf#page=1) · [p. 2](../papers/wu26g.pdf#page=2) · [p. 7](../papers/wu26g.pdf#page=7)

<a id="zh"></a>

## 表 2 与同页正文的两项参数降幅均相差 0.15 个百分点

**二级 · 局部的计算、对照、定义或复现问题**

第 7 页表 2 比较同一 DiT 模块。W16A16、W6A6、W4A4 的 Params/M 分别为 1419、592、419，表中两项降幅是 58.23% 和 70.49%。同页右栏 Compression Ability 明确引用表 2，却分别给出 58.08% 和 70.34%。第 2 页采用了表内的 70.49%。

按 100 × (1 − 量化值/基准值) 计算，即便三个显示值均有 ±0.5 M 的舍入余量，6 位降幅约在 58.2305% 至 58.3304%，4 位约在 70.4265% 至 70.5178%。同页正文两数连同其 ±0.005 个百分点的舍入余量仍低于各自下限。表内两数则与舍入相容。运算量降幅 59.43%、71.92% 在表文间一致。这是降幅报告不一致，不改变压缩方向。

<a id="en"></a>

## Two parameter reductions differ by 0.15 percentage points between Table 2 and the text

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Table 2 on p. 7 compares the same DiT module. It reports Params/M of 1419, 592 and 419 for W16A16, W6A6 and W4A4, with reductions of 58.23% and 70.49%. The paragraph headed Compression Ability on the same page explicitly cites Table 2 but gives 58.08% and 70.34%. Page 2 uses the table’s 70.49%.

Using 100 × (1 − quantized value/baseline) and allowing ±0.5 M for each displayed count gives ranges of about 58.2305% to 58.3304% for 6 bits and 70.4265% to 70.5178% for 4 bits. Both prose values remain below their respective lower limits even after allowing ±0.005 percentage points. The table values are compatible with rounding. The operation reductions of 59.43% and 71.92% agree across the table and prose. The discrepancy does not change the direction of compression.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_wu26g`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_wu26g` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py wu26g
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `85aceb4c88fb0b1d42d08d675178881677a782236334b19aa8335f3cae7bc45e`
