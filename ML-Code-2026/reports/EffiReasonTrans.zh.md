[返回目录](../README.md) · [English](EffiReasonTrans.en.md) · 二级

# 稍短的输出在算法 2 中能获得奖励，在公开函数中却一律为零

**EffiReasonTrans: RL-Optimized Reasoning for Code Translation**

Yanlin Wang, Rongyi Ou, Yanli Wang, Mingwei Liu, Jiachi Chen, Ensheng Shi, Xilin Liu, Yuchi Ma, Zibin Zheng

[IEEE TSE 52(8), 2026 · author manuscript](https://doi.org/10.1109/tse.2026.3693795) · [完整原件](../papers/EffiReasonTrans.pdf) · [原件来源](https://mingwei-liu.github.io/assets/pdf/TSE2026CodeTrans.pdf) · [Python](../checks/EffiReasonTrans.py)

[Registration](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/rl_grpo.py#L180-L202) · [Reward](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/rewards.py#L29-L53) · [Template](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/grpo_config_files/config_template.yaml#L39-L44) · [Offline excerpts](../sources/EffiReasonTrans.json)

## 署名与出处

作者主页 PDF 的首页列 Ensheng Shi、Xilin Liu、Yuchi Ma 所属单位为华为云计算技术有限公司。该稿保留 LaTeX 模板页眉，未核实期刊排版版是否相同。代码固定到项目提交 b9fedd344aacbb6e39a5229076a04e5581f939eb。

## 原文定位

PDF 第 5 页算法 2 和右栏长度奖励说明，对照 rewards.py 第 29 至 53 行、rl_grpo.py 第 180 至 202 行和配置模板第 39 至 44 行。另见第 8 页 RQ3 小结和第 9 页图 5 最右侧时延图。

## 核算

为排除计量单位的影响，先让两种规则都收到参考长度 100、输出长度 95、容差 0.1、上限 1024。算法 2 用绝对差，给出 1−5/10=0.5。公开函数却在输出短于参考时直接返回 0。输出长度改为 105 后两者都给 0.5。文稿还把参考长度定义为推理和译出代码的总词元数。脚本把推理放入提示，把 answer 作为 solution 传递，奖励函数直接用 len 取长度，未显示合并后按词元计数的步骤。

## 影响与边界

这改变了奖励较短输出的规则。另按图 5 的共同零点，逐组用蓝柱高度除以绿柱高度，Java 转 Python 约为 0.80，C++ 转 Java 约为 1.43，后者是六组中的最大值。图中可见的时延不支持小结所述的 3.2 倍提速。读数来自 PDF 矢量柱高，不能替代运行日志。没有执行训练脚本，也未认定论文实验用的就是这份代码。

## 原页摘图

[p. 1](../papers/EffiReasonTrans.pdf#page=1)

![p. 1](../evidence/EffiReasonTrans-1-p1.png)

[p. 5](../papers/EffiReasonTrans.pdf#page=5)

![p. 5](../evidence/EffiReasonTrans-2-p5.png)

[p. 5](../papers/EffiReasonTrans.pdf#page=5)

![p. 5](../evidence/EffiReasonTrans-3-p5.png)

[p. 8](../papers/EffiReasonTrans.pdf#page=8)

![p. 8](../evidence/EffiReasonTrans-4-p8.png)

[p. 9](../papers/EffiReasonTrans.pdf#page=9)

![p. 9](../evidence/EffiReasonTrans-5-p9.png)

SHA-256 · `e2c0644944b1e5e54ce1ffd165694eb9ad8a2e2e7980251fcb7c08ac89970dc2`
