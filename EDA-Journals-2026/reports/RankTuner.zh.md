[返回目录](../README.md) · [English](RankTuner.en.md) · 二级

# 表 II、III 中 36 个联合改善率都不符合印刷公式

**RankTuner: When Design Tool Parameter Tuning Meets Preference Bayesian Optimization**

Peng Xu, Su Zheng, Yuyang Ye, Chen Bai, Siyuan Xu, Hao Geng, Tsung-Yi Ho, Bei Yu

[IEEE TCAD 45(7), July 2026](https://doi.org/10.1109/tcad.2025.3628787) · [完整原件](../papers/RankTuner.pdf) · [原件来源](https://www.cse.cuhk.edu.hk/~byu/papers/J181-TCAD2026-RankTuner.pdf) · [Python](../checks/RankTuner.py)

## 署名与出处

首页列 Siyuan Xu 所属单位为华为诺亚方舟实验室。采用香港中文大学存档的 IEEE 期刊版。

## 原文定位

PDF 第 10 页（3206 页），表 II、III 和下方 Evaluation Metrics 公式。用同一组 best 与 ref 代入时，MPPI 等于 MPI1 与 MPI2 的乘积，MPAI 等于 MPI1 与 MAI 的乘积。

## 核算

以 Rocket 的 REMOTune 为例，MPI1 为 16.11%，MAI 为 −1.31%，相乘得到 −0.211%，表 III 却列 15.01%。Ours 的两项为 12.99% 和 0.91%，乘积约 0.118%，表中列 6.68%。按印刷公式，Ours 在这项应高于 REMOTune，且在该表九种方法中最高。对每项输入及输出都留出末位半单位的舍入误差后，两个表的 18 列中，每列的两个联合值仍与公式不符。

## 影响与边界

若作者在同一设计点另行优化组合目标、先按次计算再汇总，或比较性能与面积乘积的相对变化，还需要对应定义与输入。这里的次序只适用于按文中同名量直接重算的情形。独立的超体积指标不受这项换算影响。

## 原页摘图

[p. 1](../papers/RankTuner.pdf#page=1)

![p. 1](../evidence/RankTuner-1-p1.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-2-p10.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-3-p10.png)

[p. 10](../papers/RankTuner.pdf#page=10)

![p. 10](../evidence/RankTuner-4-p10.png)

SHA-256 · `3ba62852b0e48cbb00be2d592c823e1f4324c88098adcd2ceb635317f090227b`
