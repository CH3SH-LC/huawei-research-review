[返回目录](../README.md) · [English](PolicyCache.en.md) · 二级

# 单流时，收敛证明给稳态总速率划出的区间为空

**PolicyCache: Intra-flow Learning in Congestion Control**

Han Tian, Han Wang, and Wenbo Li, University of Science and Technology of China; Xudong Liao, Decang Sun, and Wenxue Li, Hong Kong University of Science and Technology; Donghui Chen, Bin Huang, and Senbo Fu, Huawei Technologies Co., Ltd.; Junxue Zhang, University of Science and Technology of China; Dian Shen, Southeast University; Kai Chen, Hong Kong University of Science and Technology

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/shen) · [完整原件](../papers/PolicyCache.pdf) · [出版方原文](https://www.usenix.org/system/files/nsdi26-tian.pdf) · [Python](../checks/PolicyCache.py)

## 署名与出处

第 1 页列 Donghui Chen、Bin Huang 和 Senbo Fu 的单位为 Huawei Technologies Co., Ltd.。

## 原文定位

第 9–10 页定理 1 和引理 1 讨论同速收敛和无排队条件。第 17 页附录 B 明确包括单流。第 19 页式 (9) 定义阈值 T=(b+1)C/(2b)，第 20 页左栏同时要求稳态总速率 S 的极限满足 C ≤ lim S < nT。

## 核算

取正容量 C、单流 n=1 和引理要求的 b>1，则 nT/C=(b+1)/(2b)<1。代入第 20 页给出的 b=900，上界约为 0.50056C，甚至小于下界 C。多流证明另有一步需要区分严格与非严格不等式。令 C=1，两流速率为 0.9 和 0.7，沿用 b=900、步幅 0.025。两流间隔大于单步交叉所需的间隔。即使两者试探方向相反，各自同向组至少包含自己，组内速率之和都超过 T。按式 (9)，这个状态下两者增加速率的概率同为零。

## 影响与边界

所以该区间不能覆盖宣称的单流情形，速率较高者的当步增加概率也未必严格更低。第二例不排除跨多步出现严格差异。两例指出证明缺口，不据此判定长期平均不公平或实测性能失效。

## 原页摘图

[p. 1](../papers/PolicyCache.pdf#page=1)

![p. 1](../evidence/PolicyCache-1-p1.png)

[p. 9](../papers/PolicyCache.pdf#page=9)

![p. 9](../evidence/PolicyCache-2-p9.png)

[p. 10](../papers/PolicyCache.pdf#page=10)

![p. 10](../evidence/PolicyCache-3-p10.png)

[p. 17](../papers/PolicyCache.pdf#page=17)

![p. 17](../evidence/PolicyCache-4-p17.png)

[p. 18](../papers/PolicyCache.pdf#page=18)

![p. 18](../evidence/PolicyCache-5-p18.png)

[p. 19](../papers/PolicyCache.pdf#page=19)

![p. 19](../evidence/PolicyCache-6-p19.png)

[p. 20](../papers/PolicyCache.pdf#page=20)

![p. 20](../evidence/PolicyCache-7-p20.png)

SHA-256 · `dc7be35a21bedfcba120ca806a5ab473a3d1fad1e73d5588d52195ea29bb269c`
