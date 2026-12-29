[返回目录](../README.md) · [English](uxb2jcCLxt.en.md) · 三级

# 同一配置的能耗合计相差 0.0050，表 9 的数值超出舍入范围

**SpikingMamba: Towards Energy-Efficient Large Language Models via Knowledge Distillation from Mamba**

Yulong Huang, Jianxiong Tang, Chao Wang, Ziyi Wang, Jianguo Zhang, Zhichao Lu, Bojun Cheng, Luziwei Leng

[TMLR](https://openreview.net/forum?id=uxb2jcCLxt) · [完整原件](../papers/uxb2jcCLxt.pdf) · [作者存档](https://arxiv.org/pdf/2510.04595v2) · [Python](../checks/uxb2jcCLxt.py)

## 署名与出处

第 1 页 Luziwei Leng 署名 ACSLab, Huawei Technologies Co., Ltd., Shenzhen。核查 arXiv 2510.04595v2，页眉标明 TMLR 2026 年 1 月。

## 原文定位

第 18 页表 9 的 1.3B SpikingMamba、SGC 关闭、Step 为 1 × ±4 的一行。另见第 20 页表 13 同一配置。

## 核算

表 9 的输入投影、输出投影、SSM 和其余项相加为 761.8833 + 88.6691 + 441.3204 + 7.4809 = 1299.3537。四个分项及总数各保留四位小数，最大舍入差为 0.00025。表 9 总数 1299.3588 差 0.0051，表 13 的 1299.3538 只差 0.0001。

## 影响与边界

按分项和或两个总数分别计算，参考能耗 6150.1188 与该配置能耗之比取四位小数均为 4.7332。该处不改变能效比较，也无法单凭表格确定未舍入的真实总数。

## 原页摘图

[p. 1](../papers/uxb2jcCLxt.pdf#page=1)

![p. 1](../evidence/uxb2jcCLxt-p1.png)

[p. 18](../papers/uxb2jcCLxt.pdf#page=18)

![p. 18](../evidence/uxb2jcCLxt-p18.png)

[p. 20](../papers/uxb2jcCLxt.pdf#page=20)

![p. 20](../evidence/uxb2jcCLxt-p20.png)

SHA-256 · `9d5a6759f75e52b76e4ea0f79be3e765322e95bb58ec973a24f043cf1d3bf3c6`
