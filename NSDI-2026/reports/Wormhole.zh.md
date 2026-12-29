[返回目录](../README.md) · [English](Wormhole.en.md) · 二级

# 从 9 小时缩短到 5 分钟，对应 108 倍加速

**Supercharging Packet-level Network Simulation of Large Model Training via Memoization and Fast-Forwarding**

Fei Long, Tsinghua University; Kaihui Gao and Li Chen, Zhongguancun Laboratory; Dan Li and Yiwei Zhang, Tsinghua University; Fei Gui, Zhongguancun Laboratory; Yitao Xing, Wenjia Wei, and Bingyang Liu, Huawei

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/long) · [完整原件](../papers/Wormhole.pdf) · [出版方原文](https://www.usenix.org/system/files/nsdi26-long.pdf) · [Python](../checks/Wormhole.py)

## 署名与出处

第 1 页列 Yitao Xing、Wenjia Wei、Bingyang Liu 的单位为 Huawei。

## 原文定位

第 2 页摘要、第 11 页图 8 附近的 Speed 段和第 13 页结尾。第 11 页把 128 张 GPU 的 GPT-13B 模拟从 9 小时缩短到 5 分钟，明确说这个例子加速超过 1,000 倍。相邻文字另列组合方案峰值 1,012 倍。

## 核算

统一成分钟，原时间除以新时间等于 540/5=108。即使 9 小时与 5 分钟分别四舍五入到整数小时、整数分钟，加速也至多为 9.5×60/4.5≈126.7 倍。若原耗时为 9 小时，达到 1,012 倍需要新耗时约 32 秒。

## 影响与边界

两段时间不能支持该例的千倍表述。单看这组数字不能判断是哪个耗时或倍率有误，也不能否定独立测得的峰值。复算对象是模拟耗时。

## 原页摘图

[p. 1](../papers/Wormhole.pdf#page=1)

![p. 1](../evidence/Wormhole-1-p1.png)

[p. 2](../papers/Wormhole.pdf#page=2)

![p. 2](../evidence/Wormhole-2-p2.png)

[p. 11](../papers/Wormhole.pdf#page=11)

![p. 11](../evidence/Wormhole-3-p11.png)

[p. 11](../papers/Wormhole.pdf#page=11)

![p. 11](../evidence/Wormhole-4-p11.png)

[p. 13](../papers/Wormhole.pdf#page=13)

![p. 13](../evidence/Wormhole-5-p13.png)

SHA-256 · `46f113c39d14a55b5f38cb0ea95a6933e5ead5b59894b2450561a9fe6914d502`
