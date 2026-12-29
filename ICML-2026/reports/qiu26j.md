[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# HyPER: Bridging Exploration and Exploitation for Scalable LLM Reasoning with Hypothesis Path Expansion and Reduction

ICML 2026 · qiu26j · [PMLR 306, pp. 102096-102118](https://proceedings.mlr.press/v306/qiu26j.html) · [完整定稿 / Full paper](../papers/qiu26j.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/qiu26j/qiu26j.pdf) · [ICML](https://icml.cc/virtual/2026/poster/65181) · [OpenReview](https://openreview.net/forum?id=G29kBVeIZt)

**首页署名 / Affiliation, p. 1**　Pengfei Zuo 3 → 3 Huawei

**PDF 页序 / PDF pages**　[p. 1](../papers/qiu26j.pdf#page=1) · [p. 19](../papers/qiu26j.pdf#page=19) · [p. 20](../papers/qiu26j.pdf#page=20)

<a id="zh"></a>

## 命题 F.1 略去各答案的路径条数，线性化后赢家可逆转

**二级 · 局部的计算、对照、定义或复现问题**

第 19 页式（26）对每个答案的支持路径求指数权重之和。令 tᵢ = θᵀφ(rᵢ)，且 |tᵢ| ≤ ε。第 20 页式（29）的展开给出 nₐ + Σtᵢ + O(nₐε²)，其中 nₐ 是支持答案 a 的路径数。固定候选集只能固定参与比较的答案，不能使每个 nₐ 相等。式（27）只保留了 Σtᵢ，丢掉的是随答案变化的常数项。

取候选集 {A,B}。支持 A 的两条路径各长 10，支持 B 的一条长 30。按式（24）长度归一化后为 1/5、1/5、3/5。令 θ = (ε,0)，置信度特征取有定义的相同值。式（27）以 3ε/5 对 2ε/5 选 B。式（26）却以 2exp(ε/5) 对 exp(3ε/5) 选 A，对任意 0 < ε < (5/2)ln 2 都如此。两者的差异不会随 ε 趋零而消失。取 K = 2 时式（31）会保留两个答案。若要得到一阶近似，需要保留 nₐ，或另加支持条数相同的条件。这个反例针对投票规则的理论解释，不能据此否定实验准确率。

<a id="en"></a>

## Proposition F.1 drops the support count and can reverse the winning answer

**Tier 2 · Local calculation, comparison, definition or reproducibility issue**

Equation (26) on p. 19 sums exponential weights over paths supporting each answer. Write tᵢ = θᵀφ(rᵢ) with |tᵢ| ≤ ε. Equation (29) on p. 20 expands this sum as nₐ + Σtᵢ + O(nₐε²), where nₐ counts the paths supporting a. Fixing the candidate set determines which answers are compared. It does not equalize their counts. Equation (27) retains only Σtᵢ, omitting an answer-dependent term.

Let the candidates be A and B. Two paths of length 10 support A and one of length 30 supports B. The normalized lengths in Eq. (24) are 1/5, 1/5 and 3/5. Take θ = (ε,0) and equal, well-defined confidence features. Equation (27) selects B by 3ε/5 versus 2ε/5. Equation (26) selects A by 2exp(ε/5) versus exp(3ε/5) whenever 0 < ε < (5/2)ln 2. The reversal persists for arbitrarily small positive ε. Both answers survive Eq. (31) with K = 2. A first-order approximation requires keeping nₐ or imposing equal support counts. This counterexample concerns the rationale for voting and does not refute reported accuracy.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_qiu26j`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_qiu26j` in [checks.py](../checks.py). Run from the ICML directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py qiu26j
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `c1736787df0622a204a51c878587fc5da8789960cdc9f04711ff7ecbd259e3d1`
