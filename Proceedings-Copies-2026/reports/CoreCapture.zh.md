[返回目录](../README.md) · [English](CoreCapture.en.md) · 二级

# 移除语义流与移除时间流的 F1 降幅在正文中对调

**CoreCapture: Anomaly-Aware System Trace Sampling for Resource-Constrained Mobile Devices**

Yongqian Sun, Xiaotian Wang, Yicheng Sui, Jintao Feng, Yue Zhang, Shenglin Zhang, Bowen Zheng, Qiang Li, Wei Liang, Dan Pei

[SIGOPS ATC 2026 · pp. 953–968](https://doi.org/10.1145/3828523.3857128) · [完整原件](../papers/CoreCapture.pdf) · [原件来源](https://nkcs.iops.ai/wp-content/uploads/2026/11/CoreCapture.pdf) · [Python](../checks/CoreCapture.py)

## 署名与出处

第 1 页列 Bowen Zheng、Qiang Li 和 Wei Liang 的单位为 Huawei。核查件为南开大学团队托管的 SIGOPS ATC 2026 排版本，出版页 953–968。

## 原文定位

第 10 页右下角把轨迹级 F1 下降约 55%–61% 归于移除语义流，把下降约 10%–12% 归于移除时间流。第 11 页表 7 按保留的模态命名两个单流变体。

## 核算

移除语义流后保留 Temporal-only。Fling 的 F1 从 0.800 变为 0.723，Animation 从 0.751 变为 0.664，分别下降 9.63% 和 11.58%。移除时间流后保留 Semantic-only，两项变为 0.362 和 0.294，分别下降 54.75% 和 60.85%。各自用完整系统分数作分母，两组区间均能还原，但对应模态相反。

## 影响与边界

按表中行名，去掉时间流产生更大的损失。该差异改变对消融结果的解释。两个场景中完整系统得分最高这一点不变。单靠论文不能确定标签和正文哪一处需要修订。

## 原页摘图

[p. 1](../papers/CoreCapture.pdf#page=1)

![p. 1](../evidence/CoreCapture-1-p1.png)

[p. 1](../papers/CoreCapture.pdf#page=1)

![p. 1](../evidence/CoreCapture-2-p1.png)

[p. 10](../papers/CoreCapture.pdf#page=10)

![p. 10](../evidence/CoreCapture-3-p10.png)

[p. 11](../papers/CoreCapture.pdf#page=11)

![p. 11](../evidence/CoreCapture-4-p11.png)

SHA-256 · `3fe128618f606947bd29e258e659d407784e9302b6623e19de32f7b8e9adfb11`
