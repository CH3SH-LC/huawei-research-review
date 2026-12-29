[返回目录](../README.md) · [English](DeepVerifier.en.md) · 二级

# 式（8）把正确和错误词元放在同等位置

**DeepVerifier: Learning to Update Test Sequences for Coverage-Guided Verification**

Yuntao Lu, Chen Bai, Yuxuan Zhao, Ziyue Zheng, Yangdi Lyu, Mingyu Liu, Bei Yu

[ACM TODAES 31(4), 70 (2026)](https://doi.org/10.1145/3721133) · [完整原件](../papers/DeepVerifier.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~byu/papers/J165-TODAES2026-DeepVerifier.pdf) · [Python](../checks/DeepVerifier.py)

## 署名与出处

首页列明 Mingyu Liu 所属单位为华为技术有限公司（武汉）。采用香港中文大学网站存档的 ACM 排版版。

## 原文定位

PDF 第 13 页式（8）及第 14 页开头。前文定义了每个词元的概率，求和下标 c 从 1 到整个词表大小。

## 核算

取仅有一个目标位置、目标为词元 1 的二元词表。式（8）给出的损失为 −ln p₁ − ln p₂。把概率从 (0.9, 0.1) 对调为 (0.1, 0.9)，两次损失都约为 2.408。均匀预测的损失反而较低，约为 1.386。因为 p₁+p₂=1 时乘积至多为 1/4，均匀分布正是该式的最优解。若只计目标词元，前两次应分别为 0.105 和 2.303。

## 影响与边界

两行等式都没有用目标指示量选出正确类别。前缀可影响预测分布，但在本例中前缀相同。按印刷式无法训练模型偏好当前位置的正确答案。实际实现可能调用标准交叉熵，不能据此认定训练结果有误。

## 原页摘图

[p. 1](../papers/DeepVerifier.pdf#page=1)

![p. 1](../evidence/DeepVerifier-1-p1.png)

[p. 13](../papers/DeepVerifier.pdf#page=13)

![p. 13](../evidence/DeepVerifier-2-p13.png)

[p. 14](../papers/DeepVerifier.pdf#page=14)

![p. 14](../evidence/DeepVerifier-3-p14.png)

SHA-256 · `8c9f40d1f01c43688afe1366b69cb3523fee661e24fe5682cc9bdd784bb8294a`
