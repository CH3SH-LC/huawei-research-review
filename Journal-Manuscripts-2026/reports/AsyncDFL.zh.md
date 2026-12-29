[返回目录](../README.md) · [English](AsyncDFL.en.md) · 二级

# 静态链路的七步预测窗口内没有完整模型的传输结束时刻

**Stabilizing Asynchronous Decentralized Federated Learning via Representation Decoupling**

Mengfan Wu, Mate Boban, Falko Dressler

[IEEE Internet of Things Journal (2026) · author copy](https://doi.org/10.1109/jiot.2026.3759080) · [完整原件](../papers/AsyncDFL.pdf) · [原件来源](https://www.tkn.tu-berlin.de/bib/wu2026stabilizing/wu2026stabilizing.pdf) · [Python](../checks/AsyncDFL.py)

[Crossref](https://api.crossref.org/works/10.1109/jiot.2026.3759080)

## 署名与出处

柏林工业大学存档的作者稿首页列 Mate Boban 为华为技术杜塞尔多夫公司海森堡研究中心成员。出版 DOI 单列，本文未核实期刊版本是否沿用该公式。

## 原文定位

第 5 页右栏下方以预测的最早结束时刻选接收方。第 6 页左栏解释发送开始后的剩余量更新。第 8 页表 III 给出静态容量、模型大小和预测步数。

## 核算

公式只搜索 t 至 t+Tpred−1。静态配置下，每条候选链路每步传 1.5 单位，七步最多传 10.5，模型大小为 15。所有候选链路均没有满足条件的时刻。即使额外算入第八步也只有 12，最早要到第十步，即 t+9 才能完成。

## 影响与边界

限制发生在选接收方的步骤。选定后，剩余量计数器允许跨越预测窗口发送。实现可以外推链路容量，或给所有未完成的候选者赋无穷大后打破平局。按印刷公式无法确定采用了什么规则，也不能据此认定仿真没有完成传输。

## 原页摘图

[p. 1](../papers/AsyncDFL.pdf#page=1)

![p. 1](../evidence/AsyncDFL-1-p1.png)

[p. 5](../papers/AsyncDFL.pdf#page=5)

![p. 5](../evidence/AsyncDFL-2-p5.png)

[p. 6](../papers/AsyncDFL.pdf#page=6)

![p. 6](../evidence/AsyncDFL-3-p6.png)

[p. 8](../papers/AsyncDFL.pdf#page=8)

![p. 8](../evidence/AsyncDFL-4-p8.png)

SHA-256 · `f9b291f4285309166b070666d6ca76fb0b377d39bdd78e1264b71ff0467ec43c`
