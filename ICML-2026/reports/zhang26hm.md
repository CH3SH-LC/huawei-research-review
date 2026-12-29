[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# Q-DiT4SR: Exploration of Detail-Preserving Diffusion Transformer Quantization for Real-World Image Super-Resolution

ICML 2026 · zhang26hm · [PMLR 306, pp. 159817-159828](https://proceedings.mlr.press/v306/zhang26hm.html) · [完整定稿 / Full paper](../papers/zhang26hm.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26hm/zhang26hm.pdf) · [ICML](https://icml.cc/virtual/2026/poster/62700) · [OpenReview](https://openreview.net/forum?id=e74RjRkirs)

**首页署名 / Affiliation, p. 1**　Yong Guo 3 → 3 Huawei

**PDF 页序 / PDF pages**　[p. 1](../papers/zhang26hm.pdf#page=1) · [p. 4](../papers/zhang26hm.pdf#page=4) · [p. 5](../papers/zhang26hm.pdf#page=5)

<a id="zh"></a>

## VaSMP 的整数分配可能越过参数加权的位宽预算

**二级 · 局部的计算、对照、定义或复现问题**

第 5 页式（14）按各层参数数目加权，要求位宽平均值等于目标值。取两个参与分配的普通线性层，参数量为 N、2N，方差为 2⁻¹⁰、2⁻⁷，目标为 4 位。式（15）的加权平均对数为 −8，式（16）给出的连续解为 3、4.5，恰好用满 12N 位。按同页贪心规则向下取整为 3、4 后只剩 N 位。第二层的优先级 2⁻⁷·4⁻⁴ 是第一层 2⁻¹⁰·4⁻³ 的两倍。[作者代码 allocation.py 第 13–38 行](https://github.com/xunzhang1128/Q-DiT4SR/blob/83d7a18280d75d52dcef35d9c6b747e90a80111c/qdit4sr/quantization/allocation.py#L13-L38)只在增加位宽前判断当前用量小于预算，没有检查本次所需的 2N 位能否放下。于是分配变为 3、5，消耗 13N 位，平均为 13/3。两层均为 4 位即可精确满足约束。

这两个方差都超过源码第 9 行的排除阈值，取不属于特殊注意力模块的层即可。反例说明从连续解转为整数解时需要额外检查剩余容量。它不否定这个例子的连续最优解，也不能说明论文实测模型的位宽超出了多少。这里仅静态核对固定版本源码，并用有理数复算预算。

<a id="en"></a>

## VaSMP can exceed the parameter-weighted budget during integer allocation

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Equation (14) on p. 5 requires the average precision weighted by layer size to equal the target. Consider two ordinary active linear layers with N and 2N parameters, variances 2⁻¹⁰ and 2⁻⁷, and target 4. The weighted log average in Eq. (15) is −8. Equation (16) gives 3 and 4.5 bits, exactly consuming the budget of 12N bits. Flooring to 3 and 4 leaves N bits. The second priority 2⁻⁷·4⁻⁴ is twice the first, 2⁻¹⁰·4⁻³. The authors’ [allocation.py, lines 13–38](https://github.com/xunzhang1128/Q-DiT4SR/blob/83d7a18280d75d52dcef35d9c6b747e90a80111c/qdit4sr/quantization/allocation.py#L13-L38) checks whether the current cost is below budget before the increment. It does not check whether another 2N bits fit. The resulting 3 and 5 bits cost 13N bits, averaging 13/3. Assigning 4 to each layer would meet the budget exactly.

Both variances clear the exclusion threshold on line 9. The example uses layers outside the named attention exceptions. It identifies a missing capacity check in conversion to integer precision. The continuous solution for this example remains valid. The example does not establish any overrun in the reported models. The check uses only static source inspection and rational arithmetic.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_zhang26hm`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_zhang26hm` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py zhang26hm
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `73b9cb4c3d3d1fb197d5ed8e33015507a0f030e83524bc7742afcab3f233c21c`
