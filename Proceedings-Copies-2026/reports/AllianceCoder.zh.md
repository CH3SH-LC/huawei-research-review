[返回目录](../README.md) · [English](AllianceCoder.en.md) · 三级

# §5.1 把初步实验指向了另一张表，CoderEval 的同名分数也有两种写法

**What to Retrieve for Effective Retrieval-Augmented Code Generation? An Empirical Study and Beyond**

Wenchao Gu, Juntao Chen, Yanlin Wang, Tianyue Jiang, Xingzhe Li, Mingwei Liu, Xilin Liu, Yuchi Ma, Zibin Zheng

[ICSE 2026 · pp. 118–130](https://doi.org/10.1145/3744916.3773224) · [完整原件](../papers/AllianceCoder.pdf) · [原件来源](https://mediatum.ub.tum.de/doc/1873779/document.pdf) · [Python](../checks/AllianceCoder.py)

[同题版本 / Related version · arXiv:2503.20589v1](https://arxiv.org/abs/2503.20589v1)

## 署名与出处

第 1 页列 Xilin Liu 和 Yuchi Ma 的单位为 Huawei Cloud Computing Technologies Co., Ltd.。核查件为慕尼黑工业大学托管的 ICSE 2026 排版本，出版页 118–130。另有同题 arXiv:2503.20589v1，两个版本不重复计数。

## 原文定位

第 5 页 §5.1 开头把比较不同检索信息的初步实验指向表 7。第 8 页表 7 按上下文是否包含 API 分组，列出 CPass 和 BPass。实际比较各信息组合的 Pass@1、Pass@3、Pass@5 的是第 4 页表 2。

## 核算

另比对第 4 页表 2、第 5 页表 4 和第 10 页表 8。GPT 的上下文加 API 组合在 RepoExec 的三个分数均为 37.75、44.51、47.04，在 CoderEval 的前两个分数均为 36.52、41.30。最后一个 Pass@5 前两表写 41.47，表 8 写 41.74，相差 0.27 个百分点。作者稿第 4 页和第 9 页也分别出现这两种读数。

## 影响与边界

确定的问题是表号指错。第 11 页说明重复实验并平均，未能确定各表是否沿用同一次汇总，因此分差只作核对提示，不据此认定任一数值有误。两数都高于表 8 中 AllianceCoder 的 41.30。

## 原页摘图

[p. 1](../papers/AllianceCoder.pdf#page=1)

![p. 1](../evidence/AllianceCoder-1-p1.png)

[p. 1](../papers/AllianceCoder.pdf#page=1)

![p. 1](../evidence/AllianceCoder-2-p1.png)

[p. 4](../papers/AllianceCoder.pdf#page=4)

![p. 4](../evidence/AllianceCoder-3-p4.png)

[p. 5](../papers/AllianceCoder.pdf#page=5)

![p. 5](../evidence/AllianceCoder-4-p5.png)

[p. 8](../papers/AllianceCoder.pdf#page=8)

![p. 8](../evidence/AllianceCoder-5-p8.png)

[p. 10](../papers/AllianceCoder.pdf#page=10)

![p. 10](../evidence/AllianceCoder-6-p10.png)

[p. 11](../papers/AllianceCoder.pdf#page=11)

![p. 11](../evidence/AllianceCoder-7-p11.png)

SHA-256 · `200fb68b41e918b3b16d82b84950a3442c1f1a2c3e214d39764be99450f762fe`
