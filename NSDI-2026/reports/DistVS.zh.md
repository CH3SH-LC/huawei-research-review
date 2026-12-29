[返回目录](../README.md) · [English](DistVS.en.md) · 三级

# 表 3 的 Deep 吞吐量把千位分隔符印成了小数点

**DistVS: Large-scale Vector Search with Compute-Memory Disaggregation**

Peiqi Yin, The Chinese University of Hong Kong; Xiao Yan, Wuhan University; Shiyuan Deng, Huawei Cloud; Hui Li, Yifan Zhu, and Xiangyu Zhi, The Chinese University of Hong Kong; Jingqi Mao, Ran Xu, and Wenliang Zhang, Huawei Cloud; James Cheng, The Chinese University of Hong Kong

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/yin) · [完整原件](../papers/DistVS.pdf) · [出版方原文](https://www.usenix.org/system/files/nsdi26-yin.pdf) · [Python](../checks/DistVS.py)

## 署名与出处

第 1 页列 Shiyuan Deng、Jingqi Mao、Ran Xu 和 Wenliang Zhang 的单位为 Huawei Cloud。

## 原文定位

第 10 页表 3 中 PipeANN 在 Deep 上写成 9.568，同行其他四项为 7,638、10,087、1047 和 12,815。§5.2 称 DistVS 比 PipeANN 平均提高 70%。第 11 页图 9 的首个吞吐量面板用千次查询每秒的量级标示曲线。

## 核算

按五个数据集等权，分别用 DistVS 的 14,292、17,007、12,962、2,207、17,955 除以 PipeANN 同列值，求平均后减 1。首项取 9,568 时得 70.29%，与正文取整一致。若按同表小数点的通常含义取 9.568，单是首列的比值就约为 1,494，五项平均增幅超过 29,000%。

## 影响与边界

只将分隔符列为排印问题。图 9 给出了量级佐证，复算不靠曲线取点。按 9,568 读时没有证据质疑这项平均增幅。

## 原页摘图

[p. 1](../papers/DistVS.pdf#page=1)

![p. 1](../evidence/DistVS-1-p1.png)

[p. 10](../papers/DistVS.pdf#page=10)

![p. 10](../evidence/DistVS-2-p10.png)

[p. 10](../papers/DistVS.pdf#page=10)

![p. 10](../evidence/DistVS-3-p10.png)

[p. 11](../papers/DistVS.pdf#page=11)

![p. 11](../evidence/DistVS-4-p11.png)

SHA-256 · `176a04a1a52005ed30151dcee34607bfc663f939765d3724f03149d7363e7707`
