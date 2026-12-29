[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# DR-MMSearchAgent: Deepening Reasoning in Multimodal Search Agents

ICML 2026 · wang26jn · [PMLR 306, pp. 131610-131626](https://proceedings.mlr.press/v306/wang26jn.html) · [完整定稿 / Full paper](../papers/wang26jn.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26jn/wang26jn.pdf) · [ICML](https://icml.cc/virtual/2026/poster/66547) · [OpenReview](https://openreview.net/forum?id=2j3QyhUw5N)

**首页署名 / Affiliation, p. 1**　Huichi Zhou 2 3 → 3 Huawei Noah’s Ark Lab

**PDF 页序 / PDF pages**　[p. 1](../papers/wang26jn.pdf#page=1) · [p. 14](../papers/wang26jn.pdf#page=14)

<a id="zh"></a>

## 附录列出的八张 H200 与 1600 GB 总显存不符

**二级 · 局部的计算、对照、定义或复现问题**

第 14 页附录 C 左栏末段写明训练使用八张 NVIDIA H200，并在括号内标注总显存 1600 GB。[NVIDIA H200 规格表](https://www.nvidia.com/en-us/data-center/h200/) 的 GPU Memory 行对 SXM 和 NVL 都列出单卡 141 GB。按此计算，八张卡合计 1128 GB，相差 472 GB。文中总量则要求每卡 200 GB。即使把单卡数值按 GiB 转为十进制 GB，也只有约 1211 GB。

同段还报告约 90% 显存利用率。依据两种容量推算实际显存占用会得到不同答案，复现时需要明确卡型、数量和容量。文中可能仅有某个字段误写，无法据此判断实际配置或推断表中准确率有误。

<a id="en"></a>

## Eight H200 GPUs do not match the stated 1,600 GB of VRAM

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

The last paragraph of Appendix C in the left column on p. 14 specifies eight NVIDIA H200 GPUs with 1,600 GB total VRAM. The GPU Memory row of [NVIDIA’s H200 specifications](https://www.nvidia.com/en-us/data-center/h200/) lists 141 GB for both SXM and NVL. Eight cards give 1,128 GB, a difference of 472 GB. The paper’s total would require 200 GB per GPU. Even treating 141 as GiB and converting the total to decimal GB gives about 1,211 GB.

The same paragraph reports about 90% memory utilization. The two capacities imply different memory footprints. Reproduction requires clarification of the model, count and capacity. A single field could be mistyped. The discrepancy does not identify the actual hardware or establish an error in accuracy.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_wang26jn`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_wang26jn` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py wang26jn
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `a62d8ce51544eb36e491a1c3af0b10aacf9f9e71de628ad7c179195f12b64a37`
