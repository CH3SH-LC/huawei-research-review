[Index](../index.en.md) · [中文](7Hwk0bvvKn.zh.md) · Tier 2

# FedLog gives a global step-size limit K times the one supported by its proof

**FedLog: Personalized Federated Classification with Less Communication and More Flexibility**

Haolin Yu, Guojun Zhang, Hongliang Li, Pascal Poupart

[TMLR](https://openreview.net/forum?id=7Hwk0bvvKn) · [Full text](../papers/7Hwk0bvvKn.pdf) · [Author copy](https://cs.uwaterloo.ca/~ppoupart/publications/federated-learning/FedLog-Personalized-Federated-Classification-with-Less-Communication-and-More-Flexibility.pdf) · [Python](../checks/7Hwk0bvvKn.py)

## Affiliation and source

Hongliang Li lists Noah’s Ark Lab, Huawei Technologies, Canada on p. 1. The Waterloo author copy carries the April 2026 TMLR header.

## Where to look

See Theorems 3–5 on p. 8. The statement of Lemma 2 on p. 20 includes K. The sum over K steps at the top of p. 21 and Theorems 3 and 4 in Appendix B.3 omit the extra factor. Theorem 5 on p. 22 also differs from the main text.

## Calculation

Let S sum the squared global gradient norms across K steps. Summing the step bounds gives a decrease term (βHF − L₂β²/2)S. Page 8 gives (βKHF − L₂β²/2)S, larger by β(K−1)HF S. Theorem 4 therefore permits β below 2KHF/L₂ in the main text and below 2HF/L₂ in the appendix. Take K=2, H=F=L₁=L₂=1, β=3, ζ=1/2, σ²=0 and ε=1. Then 3 < 4 but 3 exceeds 2. Theorem 5 sets the upper bound on ζ at 2. The numerator of C₁ on p. 22 is 2βHF−L₂β²=−3 and the denominator is 2ζ−L₁ζ²=3/4. This gives −4, while the formula on p. 8 gives 4.

## Implications and limits

The stepwise proof does not establish descent throughout the wider interval. Treating C₁>0 as an extra assumption would also narrow the scope of Theorem 5 in the appendix. The formulas agree at K=1. This comparison does not establish convergence failure in any experiment.

## Page excerpts

[p. 1](../papers/7Hwk0bvvKn.pdf#page=1)

![p. 1](../evidence/7Hwk0bvvKn-p1.png)

[p. 8](../papers/7Hwk0bvvKn.pdf#page=8)

![p. 8](../evidence/7Hwk0bvvKn-p8.png)

[p. 21](../papers/7Hwk0bvvKn.pdf#page=21)

![p. 21](../evidence/7Hwk0bvvKn-p21.png)

[p. 22](../papers/7Hwk0bvvKn.pdf#page=22)

![p. 22](../evidence/7Hwk0bvvKn-p22.png)

SHA-256 · `02ca4995e0c228474f6e09a30c9aed59b51dff0d74937fe66aee25c56caddc42`
