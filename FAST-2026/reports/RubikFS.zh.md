[返回目录](../README.md) · [English](RubikFS.en.md) · 二级

# 表 3 六个镜像的总生成耗时降幅都低于正文列出的下限

**Towards Condensed and Efficient Read-Only File System via Sort-Enhanced Compression**

Hao Huang, Yifeng Zhang, Yanqi Pan, Wen Xia, Xiangyu Zou, Darong Yang, Jubin Zhong, Hua Liao

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/huang) · [完整原件](../papers/RubikFS.pdf) · [出版方原文](https://www.usenix.org/system/files/fast26-huang.pdf) · [Python](../checks/RubikFS.py)

## 署名与出处

第 1 页把 Jubin Zhong 与 Hua Liao 列在 Huawei Technologies Co., Ltd。

## 原文定位

第 14 页 §7 的 Image generation time 段称生成时间减少 21.97%–74.39%，引用第 12 页表 3。表中 No Sort 给出基础秒数，No Grouper 和 RubikFS 两列给出相对基础值的带符号变化量。

## 核算

把三列记作 B、N、R。启用分组后，相对未分组的总耗时降幅为 (N−R)/(B+N)。例如 Yocto 从 84.73+16.44=101.17 秒降到 84.73+4.21=88.94 秒，节约 12.09%。若只看额外耗时，则是 (16.44−4.21)/16.44≈74.39%。Harm-3518 同样按额外耗时可得到 21.97%。按表的顺序算六个总耗时，降幅为 2.48%、17.63%、12.91%、6.27%、12.09%、4.29%。Harm-3861 的两个变化量为负，计算总耗时时保留负号。

## 影响与边界

表中的六个镜像确实都受益于分组。正文范围适用于正额外耗时的相对降幅，直接用它描述整个镜像的生成时间会高估节约幅度。这项复算不涉及运行期读取性能。

## 原页摘图

[p. 1](../papers/RubikFS.pdf#page=1)

![p. 1](../evidence/RubikFS-1-p1.png)

[p. 12](../papers/RubikFS.pdf#page=12)

![p. 12](../evidence/RubikFS-2-p12.png)

[p. 14](../papers/RubikFS.pdf#page=14)

![p. 14](../evidence/RubikFS-3-p14.png)

SHA-256 · `223941d786238df1888b79f925ea94a98c524f234d9077397e1d0f5a70a0c187`
