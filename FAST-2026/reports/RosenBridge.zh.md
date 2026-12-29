[返回目录](../README.md) · [English](RosenBridge.en.md) · 二级

# 表 1 的五项时延比合计少 12.5 微秒，图 14 的降幅范围也与正文不符

**RosenBridge: A Framework for Enabling Express I/O Paths Across the Virtualization Boundary**

Shi Qiu, Li Wang, Jianqin Yan, Ruofan Xiong, Leping Yang, Xin Yao, Renhai Chen, Gong Zhang, Dongsheng Li, Jiwu Shu, Yiming Zhang

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/qiu) · [完整原件](../papers/RosenBridge.pdf) · [出版方原文](https://www.usenix.org/system/files/fast26-qiu.pdf) · [Python](../checks/RosenBridge.py)

## 署名与出处

第 1 页列 Xin Yao、Renhai Chen 和 Gong Zhang 的单位为 Huawei。

## 原文定位

第 4 页表 1 分解 4 KB 随机读时延。第 13 页左栏 Latency 段称单线程下 RosenGDS 相对 virtio-blk 降低 27.5%–56.4%，指向图 14。

## 核算

表 1 五项为 7.4、2.8、5.1、3.1 和 4.6 微秒，和为 23.0，表列总数为 35.5。第三项 KVM/QEMU 的 5.1 只占总数的 14.37%，该行却给出 49.6%。保留其他四项与总数，第三项应为 17.6，所占比例约为 49.6%。另按图 14 左图从 4K 到 4M 的六组柱顶数值，逐组计算 1−RosenGDS/virtio-blk，得 52.51%、42.31%、40.70%、27.06%、26.20%、32.50%。即便每个时延允许偏差 0.05 微秒，最大降幅也不足 53%。

## 影响与边界

17.6 是与合计、百分比相容的反推值，真实测量值仍需原始记录确认。图 14 六组都显示时延降低，此处质疑的是降幅范围。这两处使用的负载不同，各自在同一张表或图内核对。

## 原页摘图

[p. 1](../papers/RosenBridge.pdf#page=1)

![p. 1](../evidence/RosenBridge-1-p1.png)

[p. 4](../papers/RosenBridge.pdf#page=4)

![p. 4](../evidence/RosenBridge-2-p4.png)

[p. 13](../papers/RosenBridge.pdf#page=13)

![p. 13](../evidence/RosenBridge-3-p13.png)

[p. 13](../papers/RosenBridge.pdf#page=13)

![p. 13](../evidence/RosenBridge-4-p13.png)

SHA-256 · `50976016b8a02c03467219777aa12025b36939db1d5cd0d5b393749bce9beff7`
