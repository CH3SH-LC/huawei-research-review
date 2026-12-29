[返回目录](../README.md) · [English](7Hwk0bvvKn.en.md) · 二级

# FedLog 正文给出的全局步长上限是附录证明所支持上限的 K 倍

**FedLog: Personalized Federated Classification with Less Communication and More Flexibility**

Haolin Yu, Guojun Zhang, Hongliang Li, Pascal Poupart

[TMLR](https://openreview.net/forum?id=7Hwk0bvvKn) · [完整原件](../papers/7Hwk0bvvKn.pdf) · [作者存档](https://cs.uwaterloo.ca/~ppoupart/publications/federated-learning/FedLog-Personalized-Federated-Classification-with-Less-Communication-and-More-Flexibility.pdf) · [Python](../checks/7Hwk0bvvKn.py)

## 署名与出处

第 1 页 Hongliang Li 的单位为 Noah’s Ark Lab, Huawei Technologies, Canada。滑铁卢大学作者存档的页眉标明 TMLR 2026 年 4 月。

## 原文定位

第 8 页定理 3–5。第 20 页引理 2 的陈述带有 K，但第 21 页顶部把 K 步相加后，证明及附录 B.3 的定理 3、4 都没有这个额外因子。第 22 页定理 5 的系数也与正文不同。

## 核算

记 S 为 K 个全局梯度的平方范数之和。逐步相加得到的下降项为 (βHF − L₂β²/2)S。第 8 页改成 (βKHF − L₂β²/2)S，多了 β(K−1)HF S。于是正文定理 4 允许 β 小于 2KHF/L₂，附录只给出 2HF/L₂。取 K=2，H=F=L₁=L₂=1，β=3，ζ=1/2，σ²=0，ε=1。β 满足 3 < 4，却不满足 3 < 2。定理 5 对 ζ 的上界为 2。第 22 页 C₁ 的分子为 2βHF−L₂β²=−3，分母为 2ζ−L₁ζ²=3/4，故 C₁=−4，正文公式则为 4。

## 影响与边界

按单步推导，附录无法保证较宽区间内的下降。若把 C₁>0 当作额外假设，附录定理 5 的适用范围也相应缩小。K=1 时两式相同。这是对证明与条件的核查，未据此否定算法在给定实验中的收敛性。

## 原页摘图

[p. 1](../papers/7Hwk0bvvKn.pdf#page=1)

![p. 1](../evidence/7Hwk0bvvKn-p1.png)

[p. 8](../papers/7Hwk0bvvKn.pdf#page=8)

![p. 8](../evidence/7Hwk0bvvKn-p8.png)

[p. 21](../papers/7Hwk0bvvKn.pdf#page=21)

![p. 21](../evidence/7Hwk0bvvKn-p21.png)

[p. 22](../papers/7Hwk0bvvKn.pdf#page=22)

![p. 22](../evidence/7Hwk0bvvKn-p22.png)

SHA-256 · `02ca4995e0c228474f6e09a30c9aed59b51dff0d74937fe66aee25c56caddc42`
