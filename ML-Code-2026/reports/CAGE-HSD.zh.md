[返回目录](../README.md) · [English](CAGE-HSD.en.md) · 二级

# 按公开说明合并目标设计样本，表 IV 的 3534 次误报对应 4.66%

**From Contrastive to Generative Alignment: Large-Scale Hierarchical Multimodal Pretraining for Hotspot Detection**

Xinyun Zhang, Yuyang Chen, Yiwen Wu, Su Zheng, Ran Chen, Min Li, Hao Geng, Binwu Zhu, Mingxuan Yuan, Bei Yu

[IEEE TCAD 45(10), October 2026](https://doi.org/10.1109/tcad.2026.3660602) · [完整原件](../papers/CAGE-HSD.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~byu/papers/J192-TCAD2026-CAGE-HSD.pdf) · [Python](../checks/CAGE-HSD.py)

[Counts](https://github.com/yxgnahz/OpenHSDBench/blob/2886354292c85fb87d8d3f76e5d3276f531c7db1/README.md#L28-L35) · [Protocol](https://github.com/yxgnahz/OpenHSDBench/blob/2886354292c85fb87d8d3f76e5d3276f531c7db1/README.md#L103-L109) · [Offline excerpts](../sources/CAGE-HSD.json)

## 署名与出处

首页列 Ran Chen 和 Mingxuan Yuan 所属单位为华为（深圳）。PDF 为香港中文大学存档的 IEEE 排版版。第 2 页列出的 OpenHSDBench 以提交 2886354292c85fb87d8d3f76e5d3276f531c7db1 为准。

## 原文定位

第 3 页式（1）定义误报率为误报数除以评测集的非热点数。第 8 页表 I 给样本数，第 9 页左栏指定以 Via-1 训练、以 Via-2 至 Via-4 评测，表 IV 给出误报数及比例。仓库 README 第 108 至 109 行要求目标设计合并训练和测试两部分。

## 核算

按公开说明，三个目标的非热点数依次为 11231+7465、18418+12483、13797+12445，共 75839。3534/75839≈4.66%，表中为 10.91%。即使把所有误报放在最小的目标设计上，再将三项误报率等权平均，上限也只有 3534/18696/3≈6.30%。若只用测试部分的 32393 个非热点，则 3534/32393≈10.91%。

## 影响与边界

差异出现在论文结果与项目复现说明之间。只用测试部分可以解释这一个比例，因而不能仅凭该差异认定表中数字算错，也不能推断训练用了哪些样本。重复实验若对同一固定样本集平均，分母仍不变。

## 原页摘图

[p. 1](../papers/CAGE-HSD.pdf#page=1)

![p. 1](../evidence/CAGE-HSD-1-p1.png)

[p. 2](../papers/CAGE-HSD.pdf#page=2)

![p. 2](../evidence/CAGE-HSD-2-p2.png)

[p. 3](../papers/CAGE-HSD.pdf#page=3)

![p. 3](../evidence/CAGE-HSD-3-p3.png)

[p. 8](../papers/CAGE-HSD.pdf#page=8)

![p. 8](../evidence/CAGE-HSD-4-p8.png)

[p. 9](../papers/CAGE-HSD.pdf#page=9)

![p. 9](../evidence/CAGE-HSD-5-p9.png)

[p. 9](../papers/CAGE-HSD.pdf#page=9)

![p. 9](../evidence/CAGE-HSD-6-p9.png)

SHA-256 · `27c5eab18fbc99c31baebd7104abfb95ebf847188002c864bf3ca5c1e24d81b8`
