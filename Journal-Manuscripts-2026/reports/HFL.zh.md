[返回目录](../README.md) · [English](HFL.en.md) · 三级

# 附录式（31）、（32）的左边少了梯度符号

**Hierarchical Federated Learning in Device-to-Device Networks With Learning-Topology Co-Optimization**

Mengfan Wu, Mate Boban, Falko Dressler

[IEEE TMC 25(8), 12488–12505 (2026) · author copy](https://doi.org/10.1109/tmc.2026.3673393) · [完整原件](../papers/HFL.pdf) · [原件来源](https://www.tkn.tu-berlin.de/bib/wu2026hierarchical/wu2026hierarchical.pdf) · [Python](../checks/HFL.py)

[Crossref](https://api.crossref.org/works/10.1109/tmc.2026.3673393)

## 署名与出处

柏林工业大学存档的作者稿首页列 Mengfan Wu 和 Mate Boban 所属单位为华为技术杜塞尔多夫公司慕尼黑研究中心。未确认这一排印是否出现在期刊版。

## 原文定位

第 8 页假设 4.1 至 4.5，第 9 页式（11），第 23 页式（30）至（32）。式（30）和正文式（11）左侧是梯度范数平方的平均值，式（31）、（32）却直接写了函数值的范数平方。

## 核算

令每个样本的损失恒为 2。所有梯度均为零，满足光滑性及梯度上界 G=1，抽样误差和层间梯度差均为零。只取一轮，正权重的最大值和最小值相等。取任意满足上限的正步长，首尾损失之差为零。式（32）按字面给出 4 ≤ 4/3。补回梯度后为 0 ≤ 4/3。

## 影响与边界

上下文足以还原证明所讨论的对象。此处只标注会改变数学含义的排印遗漏，反例不针对正文梯度界，也不涉及实验结论。

## 原页摘图

[p. 1](../papers/HFL.pdf#page=1)

![p. 1](../evidence/HFL-1-p1.png)

[p. 8](../papers/HFL.pdf#page=8)

![p. 8](../evidence/HFL-2-p8.png)

[p. 8](../papers/HFL.pdf#page=8)

![p. 8](../evidence/HFL-3-p8.png)

[p. 9](../papers/HFL.pdf#page=9)

![p. 9](../evidence/HFL-4-p9.png)

[p. 23](../papers/HFL.pdf#page=23)

![p. 23](../evidence/HFL-5-p23.png)

SHA-256 · `4893d8bf6f8659060cd5378b6299bde30914364a38c1f5c2051fdc7554ad48e1`
