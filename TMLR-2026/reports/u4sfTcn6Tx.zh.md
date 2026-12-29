[返回目录](../README.md) · [English](u4sfTcn6Tx.en.md) · 二级

# 128K 下 5.16 倍的峰值吞吐量属于纯 Mamba2，混合模型最高为 2.62 倍

**When Perplexity Lies: Generation-Focused Distillation of Hybrid Sequence Models**

Juan Gabriel Kostelec, Qinghai Guo

[TMLR](https://openreview.net/forum?id=u4sfTcn6Tx) · [完整原件](../papers/u4sfTcn6Tx.pdf) · [作者存档](https://arxiv.org/pdf/2603.26556v3) · [Python](../checks/u4sfTcn6Tx.py)

## 署名与出处

第 1 页 Juan Gabriel Kostelec 署名 Huawei Switzerland，Qinghai Guo 署名 ACS Lab, Huawei Technologies。核查 arXiv 2603.26556v3，页眉标明 TMLR 2026 年 9 月。

## 原文定位

第 11 页 §5.3.1 将 128K 下约五倍的峰值吞吐量归给混合模型，并指向附录 P。对读第 34 页图 8、其后文字及第 35 页表 24 的模型定义。另见第 20 页表 6 和表下说明。

## 核算

图 8 对不同批量取吞吐量峰值。最右侧 128K 组按图例分别为全注意力 1.00、纯 Mamba2 5.16、纯 KDA 3.44、混合 Mamba2 2.62、混合 KDA 2.21。表 24 明确混合模型保留 7 层注意力，不能把纯模型并入。另按表 6 的维度、每层 Q/K/V/O 投影及三矩阵门控 MLP 估算，28 层主矩阵共 440,401,920 个参数，加一份共享嵌入 151,936×1,024 后为 595,984,384。约 596M 与包含嵌入相符，表后却称不含嵌入。

## 影响与边界

混合方案仍有吞吐优势，但文中约五倍的峰值不能同时用来说明保留注意力层方案的表现。参数核算假定标准门控结构，忽略小规模归一化项。未读取权重、测量硬件或更改论文的质量评测。

## 原页摘图

[p. 1](../papers/u4sfTcn6Tx.pdf#page=1)

![p. 1](../evidence/u4sfTcn6Tx-p1.png)

[p. 11](../papers/u4sfTcn6Tx.pdf#page=11)

![p. 11](../evidence/u4sfTcn6Tx-p11.png)

[p. 34](../papers/u4sfTcn6Tx.pdf#page=34)

![p. 34](../evidence/u4sfTcn6Tx-p34.png)

[p. 35](../papers/u4sfTcn6Tx.pdf#page=35)

![p. 35](../evidence/u4sfTcn6Tx-p35.png)

[p. 20](../papers/u4sfTcn6Tx.pdf#page=20)

![p. 20](../evidence/u4sfTcn6Tx-p20.png)

SHA-256 · `b01b5b5de79e095f8d910b1beaf0b13e72f7a512469f1f91dae35470f6dc63a0`
