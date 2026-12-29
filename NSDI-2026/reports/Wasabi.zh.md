[返回目录](../README.md) · [English](Wasabi.en.md) · 二级

# 四组对照中有两组的 Pod 创建次数降幅不到 98%

**Hierarchical Integration of WebAssembly in Serverless for Efficiency and Interoperability**

Mohammadamin Baqershahi, Changyuan Lin, and Visal Saosuo, University of British Columbia; Paul Chen, Huawei Technologies Canada; Mohammad Shahrad, University of British Columbia

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/baqershahi) · [完整原件](../papers/Wasabi.pdf) · [出版方原文](https://www.usenix.org/system/files/nsdi26-baqershahi.pdf) · [Python](../checks/Wasabi.py)

## 署名与出处

第 1 页列 Paul Chen 的单位为 Huawei Technologies Canada。

## 原文定位

第 9 页右栏的 Service Time Reduction 段称相对各基线的 Pod 创建次数降幅超过 98%。第 10 页图 5 右上小图给出五根柱的整数标签。

## 核算

按图例顺序，Knative 并发为 1、并发为 2、Knative+Wasmedge、Spin 的创建次数为 949、738、1073、246，Wasabi 为 16。逐个用 1 减去 16 与基线之比，降幅依次为 98.31%、97.83%、98.51%、93.50%。即使以四个基线次数的算术均值 751.5 为分母，降幅也只有 97.87%。

## 影响与边界

相对每个基线都有大幅减少。超过 98% 只适用于其中两个配置。这里没有从创建次数反推服务时延或资源用量。

## 原页摘图

[p. 1](../papers/Wasabi.pdf#page=1)

![p. 1](../evidence/Wasabi-1-p1.png)

[p. 9](../papers/Wasabi.pdf#page=9)

![p. 9](../evidence/Wasabi-2-p9.png)

[p. 9](../papers/Wasabi.pdf#page=9)

![p. 9](../evidence/Wasabi-3-p9.png)

[p. 10](../papers/Wasabi.pdf#page=10)

![p. 10](../evidence/Wasabi-4-p10.png)

SHA-256 · `66a059230868c835dbeff0a52ef80e4bcdfb57cf83aaf18b11b334e2320a87e7`
