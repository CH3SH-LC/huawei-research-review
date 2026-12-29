[返回目录](../README.md) · [English](CFMoE.en.md) · 二级

# 表 3 三项模型分数差和一项缓存指标差与同行数值不符

**CFMoE: Cache-Friendly Mixture of Experts Model Serving System on Edge Devices**

Haoyu Zhang, Hongyi Wang, Jianwei Zheng, Yu Li, Tianyang Jiang, Zhenhua Li, Ning Jia

[MobiCom 2026 · pp. 780–795](https://doi.org/10.1145/3795866.3844455) · [完整原件](../papers/CFMoE.pdf) · [原件来源](https://www.thucloud.com/zhenhua/papers/[MobiCom'26]%20Cache%20Friendly%20MoE.pdf) · [Python](../checks/CFMoE.py)

## 署名与出处

第 1 页 Jianwei Zheng、Yu Li、Tianyang Jiang 和 Ning Jia 等人署名 Huawei Technologies Co., Ltd。核查件为清华大学团队托管的 MobiCom 2026 排版本，出版页 780–795。

## 原文定位

第 13 页表 3 表注要求模型分数用 CFMoE 减 LoD，缓存指标 ECR 用 CFMoE 减共享基线。第 10 页右栏另把 ECR 的增幅范围写成 0.011 到 0.266。

## 核算

模型分数三行分别为 Alpaca 的 0.198−0.186=0.012、WikiText 的 0.145−0.128=0.017、SAMSum 的 0.186−0.198=−0.012。表列增幅依次为 0.007、0.011、−0.007。SAMSum 的 ECR 为 0.510−0.497=0.013，表列 0.011。若两个分项和差值分别四舍五入到三位小数，累计偏差最多 0.0015，四处的偏差均大于这个上限。

## 影响与边界

三项模型得分变化的方向不受影响。十二行显示的 ECR 差值平均为 0.11717，仍与正文的 0.117 相容。差异涉及单项增幅和范围下限。

## 原页摘图

[p. 1](../papers/CFMoE.pdf#page=1)

![p. 1](../evidence/CFMoE-1-p1.png)

[p. 1](../papers/CFMoE.pdf#page=1)

![p. 1](../evidence/CFMoE-2-p1.png)

[p. 10](../papers/CFMoE.pdf#page=10)

![p. 10](../evidence/CFMoE-3-p10.png)

[p. 13](../papers/CFMoE.pdf#page=13)

![p. 13](../evidence/CFMoE-4-p13.png)

SHA-256 · `45d039423b316956b554aad4b6eecaf42fd208c1db36eec9da55d9235c977b07`
