# ElasticDiT · SD-3.5-medium 的四项均值

**二级 · 仅限链接**　[English](README.en.md) · [核算脚本](check.py) · [作者稿 2605.15684v1](https://arxiv.org/abs/2605.15684v1) · [表 1 所在页](https://arxiv.org/pdf/2605.15684v1#page=9)

*ElasticDiT: Efficient Diffusion Transformers via Elastic Architecture and Sparse Attention for High-Resolution Image Generation on Mobile Devices*  
Kunpeng Du、Haizhen Xie、Sen Lu、Lei Yu、Binglei Bao、Huaao Tang、Chuntao Liu、Hao Wu、Yang Zhao、Zhicai Huang、Heyuan Gao、Zhijun Tu、Jie Hu、Xinghao Chen

第 1 页以双剑号标注通讯作者 Jie Hu 和 Xinghao Chen，指向 Huawei Technologies。该版为 2026 年 5 月 15 日的公开作者技术报告，首页印有限制分发标记。本目录只给出公开链接、核算所需数字和脚本，不附原稿。

## 读表与复算

第 9 页表 1 左半列出四个视觉领域的 HPSv2.1 分数及其平均值。SD-3.5-medium 行按 Photo、Animation、Concept、Paint 的顺序计算，得到

```text
(29.11 + 33.39 + 32.40 + 32.11) / 4 = 31.7525
```

表列 **31.57**，相差 0.1825。即使四个分项各有 0.005 舍入误差，平均也至少为 31.7475，仍高于 31.57 加 0.005 的上限。

这会改变与同表 PixArt 的相对位置。按表列平均值，31.57 低于 PixArt 的 31.65。由分项等权计算，两者分别为 31.7525 和 31.6475，SD-3.5-medium 反而高 0.105。该变化不影响 ElasticDiT 这行高于两者的关系。

## 能否采用统一的非等权平均

假定四个领域权重非负、和为 1，表内各模型共用。对每一行计算四个差值，每个差值都是 100 ×（分项 − 表列平均）。考虑分项与均值的舍入后，各行的加权差值须在 −1 至 1 之间。

按表 1 前四行顺序，以 118、−151、54、−14 为系数逐列相加。四个结果为 1074、958、958、985。它们的任意加权平均至少为 958，而按各行容许误差推得的上限只有 118+151+54+14=337。故统一非负权重也不能解释这些数值。

核算只针对这版表格。若各行使用了不同权重或未列出的评估子集，需要相应说明。无法据此断定分项或均值中哪一个应改。未运行模型。

## 离线核验

用 Python 3 执行 `python check.py`，只需标准库。脚本按原表录入的数字计算。可传入已持有的原稿路径 `python check.py paper.pdf`，额外比对版本文件的 SHA-256。脚本不会联网或下载文件。

所核原稿的 SHA-256 为 `67a0bb9b0c5579e2a5dcd92bb82bcaa4e53984955fd271b8a54fab2173c70175`。
