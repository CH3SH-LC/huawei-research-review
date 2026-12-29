[Index](../index.en.md) · [中文](uxb2jcCLxt.zh.md) · Tier 3

# Energy totals for one configuration differ by 0.0050, beyond rounding in Table 9

**SpikingMamba: Towards Energy-Efficient Large Language Models via Knowledge Distillation from Mamba**

Yulong Huang, Jianxiong Tang, Chao Wang, Ziyi Wang, Jianguo Zhang, Zhichao Lu, Bojun Cheng, Luziwei Leng

[TMLR](https://openreview.net/forum?id=uxb2jcCLxt) · [Full text](../papers/uxb2jcCLxt.pdf) · [Author copy](https://arxiv.org/pdf/2510.04595v2) · [Python](../checks/uxb2jcCLxt.py)

## Affiliation and source

On p. 1, Luziwei Leng lists ACSLab, Huawei Technologies Co., Ltd., Shenzhen. The inspected arXiv 2510.04595v2 carries the January 2026 TMLR header.

## Where to look

See the 1.3B SpikingMamba row without SGC at step 1 × ±4 in Table 9 on p. 18 and the corresponding row in Table 13 on p. 20.

## Calculation

The input projection, output projection, SSM and other costs sum to 761.8833 + 88.6691 + 441.3204 + 7.4809 = 1299.3537. Rounding four entries and their total to four decimal places allows a discrepancy of 0.00025. Table 9 gives 1299.3588, off by 0.0051. Table 13 gives 1299.3538, off by only 0.0001.

## Implications and limits

Dividing the reference cost of 6150.1188 by the component sum or either total gives 4.7332 to four decimal places. The efficiency comparison is unchanged. These tables do not determine the unrounded total.

## Page excerpts

[p. 1](../papers/uxb2jcCLxt.pdf#page=1)

![p. 1](../evidence/uxb2jcCLxt-p1.png)

[p. 18](../papers/uxb2jcCLxt.pdf#page=18)

![p. 18](../evidence/uxb2jcCLxt-p18.png)

[p. 20](../papers/uxb2jcCLxt.pdf#page=20)

![p. 20](../evidence/uxb2jcCLxt-p20.png)

SHA-256 · `9d5a6759f75e52b76e4ea0f79be3e765322e95bb58ec973a24f043cf1d3bf3c6`
