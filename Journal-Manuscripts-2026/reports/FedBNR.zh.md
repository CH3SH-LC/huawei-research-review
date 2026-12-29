[返回目录](../README.md) · [English](FedBNR.en.md) · 二级

# 定理 3.5 把必然发生的误差事件的概率限定在 6.85% 以下

**FedBNR: A Fully Global Federated Gaussian Process**

Haolin Yu, Kaiyang Guo, Mahdi Karami, Guojun Zhang, Hongliang Li, Xi Chen, Pascal Poupart

[Machine Learning 115(3), 72 (2026) · author copy](https://doi.org/10.1007/s10994-025-06936-5) · [完整原件](../papers/FedBNR.pdf) · [原件来源](https://cs.uwaterloo.ca/~ppoupart/publications/federated-learning/FedBNR-A-Fully-Global-Federated-Gaussian-Process.pdf) · [Python](../checks/FedBNR.py)

[Crossref](https://api.crossref.org/works/10.1007/s10994-025-06936-5)

## 署名与出处

作者稿首页以数字 3 将 Kaiyang Guo、Hongliang Li、Xi Chen 列在华为诺亚方舟实验室。核查对象为滑铁卢大学存档的稿件，期刊出版记录单列，未确认出版版保留此式。

## 原文定位

第 8 页式（12）、（13）定义核及近似量，第 9 页命题 3.4 和定理 3.5 给出多项式构造和概率界。第 30 页定理 6 的证明给出了单个特征的取值范围。

## 核算

取输入维度 p=1，次数为 1，常数项为 9，区间 [3,6]，x=x′=6，抽样次数 m=3，阈值 t=3。真值为 45。每次抽样以相等概率选中 √18 或 √72，两个相同输入的特征乘积为 18 或 72。三次之和只可能是 54、108、162、216。按式（13）除以 m−1 得 27、54、81、108。即使改除以 m，也只得到 18、36、54、72。两种算法到 45 的最小距离都是 9，所以误差至少为 3 的概率为 1。定理中的 v=√72/√18=2，上界却为 2 exp(−54/16) ≈ 0.06844。

## 影响与边界

该概率界在允许的正输入上失效。特征的上下界之比不随尺度改变，但误差是特征乘积的绝对误差。换成通常的样本平均也不能解决这个问题。这个反例针对有限样本保证，不否定核的极限表示或联邦学习实验。

## 原页摘图

[p. 1](../papers/FedBNR.pdf#page=1)

![p. 1](../evidence/FedBNR-1-p1.png)

[p. 8](../papers/FedBNR.pdf#page=8)

![p. 8](../evidence/FedBNR-2-p8.png)

[p. 9](../papers/FedBNR.pdf#page=9)

![p. 9](../evidence/FedBNR-3-p9.png)

[p. 30](../papers/FedBNR.pdf#page=30)

![p. 30](../evidence/FedBNR-4-p30.png)

SHA-256 · `1011f5ae0665cebe6504d2e0a481105ac547a73aa820484d9cc749d8413d9fc5`
