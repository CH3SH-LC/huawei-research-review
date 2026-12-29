[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# Contextual Rollout Bandits for Reinforcement Learning with Verifiable Rewards

ICML 2026 · lu26aj · [PMLR 306, pp. 81659-81687](https://proceedings.mlr.press/v306/lu26aj.html) · [完整定稿 / Full paper](../papers/lu26aj.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/lu26aj/lu26aj.pdf) · [ICML](https://icml.cc/virtual/2026/poster/60796) · [OpenReview](https://openreview.net/forum?id=weMYE1B16x)

**首页署名 / Affiliation, p. 1**　Yu Luo 3 → 3 Huawei

**PDF 页序 / PDF pages**　[p. 1](../papers/lu26aj.pdf#page=1) · [p. 6](../papers/lu26aj.pdf#page=6) · [p. 15](../papers/lu26aj.pdf#page=15) · [p. 16](../papers/lu26aj.pdf#page=16) · [p. 17](../papers/lu26aj.pdf#page=17) · [p. 18](../papers/lu26aj.pdf#page=18) · [p. 19](../papers/lu26aj.pdf#page=19)

<a id="zh"></a>

## 引理 B.3 将带偏置网络的插值结论用于无偏置网络

**二级 · 局部的计算、对照、定义或复现问题**

第 15 页附录 B.1 把选择器写成线性变换和 ReLU 的复合，参数表只列权重矩阵。第 16 页引理 B.3 称，只要输入互异、标签位于 [−1,1]，深度和宽度满足给定条件，就能精确拟合。取 L = 3、m = 10、N = 2，输入为十维向量 e₁ 和 2e₁，标签都取 1。宽度条件左侧为 4⌊10/2⌋² = 100。线性变换和 ReLU 都保持正比例，逐层复合后仍有 s(2e₁) = 2s(e₁)。因此两个输出不可能同时等于 1。[Yun 等原文](https://proceedings.neurips.cc/paper_files/paper/2019/file/dbea3d0e2a17c170c412c74273778159-Paper.pdf)在定理 3.1 前定义网络时，明确把各层偏置 b 列入参数。去掉偏置后不能直接照用这条结论。

反例只针对引理 B.3 明写的任意互异输入。第 18 页援引该引理证明定理 5.3，但第 6 页假设 5.1 要求臂向量为单位向量。这里的第二个输入不满足该条件，故不能由此否定定理 5.3。另有一处编号错误。第 19 页按顺序把引理 B.4、B.5、B.6 对应到事件 E₁、E₂、E₃，随后调用引理 B.6 时写成了 E₂。上下文已经取三事件交集，改成 E₃ 即可。

<a id="en"></a>

## Lemma B.3 applies a memorization result to a network without biases

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Appendix B.1 on p. 15 defines the selector as a composition of linear maps and ReLUs. Its parameter list contains only weight matrices. Lemma B.3 on p. 16 claims exact fitting of distinct inputs with labels in [−1,1] given sufficient depth and width. Set L = 3, m = 10 and N = 2. Take the ten-dimensional inputs e₁ and 2e₁, both labeled 1. The left side of the width condition is 4⌊10/2⌋² = 100. Each linear map and ReLU preserves positive scaling, so their composition satisfies s(2e₁) = 2s(e₁). The two outputs cannot both equal 1. The network defined before Theorem 3.1 in [Yun et al.](https://proceedings.neurips.cc/paper_files/paper/2019/file/dbea3d0e2a17c170c412c74273778159-Paper.pdf) explicitly includes layer biases b. Removing those parameters changes the claim.

The counterexample concerns the unrestricted quantifier in Lemma B.3. Page 18 invokes it for Theorem 5.3, but Assumption 5.1 on p. 6 requires unit arm vectors. The second input violates this condition, so the example does not disprove Theorem 5.3. There is also a cross-reference error. Page 19 assigns events E₁, E₂ and E₃ to Lemmas B.4, B.5 and B.6 in order, then cites E₂ when invoking Lemma B.6. The argument already conditions on the intersection of all three events, so E₃ suffices as a correction.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_lu26aj`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_lu26aj` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py lu26aj
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `c17c9e4abfffeba5a1e6ef95b0f71e6d9040bcba39d2069a8fa3547841b1e466`
