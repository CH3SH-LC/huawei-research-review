[返回目录](../README.md) · [English](AITurbo.en.md) · 二级

# 38B 未启用 ZeRO 时，AITurbo 的 XPU 时间损耗高于文中 Gemini 对照

**Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations**

Yingyi Hao, Ting Yao, Xingda Wei, Dingyan Zhang, Tianle Sun, Yiwen Zhang, Zhiyong Fu, Huatao Wu, Rong Chen

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/hao) · [完整原件](../papers/AITurbo.pdf) · [出版方原文](https://www.usenix.org/system/files/fast26-hao.pdf) · [Python](../checks/AITurbo.py)

## 署名与出处

第 1 页列 Ting Yao、Yiwen Zhang、Zhiyong Fu 和 Huatao Wu 的单位为 Huawei Cloud。

## 原文定位

第 11 页 §5.1 的 Wasted XPU time 段称 AITurbo 一贯比其他基线减少更多时间损耗，援引第 12 页图 16。图 13 和图 16 都将 38B 和 38B w/ ZeRO 分列为最后两组。

## 核算

按图例比较倒数第二组。图 16 的蓝柱 Gemini 为 2.0%，绿柱 AITurbo 为 2.1%，AITurbo 多损耗 0.1 个百分点。相应的图 13 也显示检查点耗时为 9 秒和 10 秒。换到最后一组启用 ZeRO，损耗则是 3.4% 对 3.3%，顺序相反。按六组标值，AITurbo 的损耗在五组较低，一组较高。

## 影响与边界

这个例外限定了一贯占优的范围。按论文说明，作者在 Megatron 中实现 Gemini 的主要技术，本次比较仅指图内这套对照。图 16 依据故障率和检查点频率公式估算，未重跑系统。

## 原页摘图

[p. 1](../papers/AITurbo.pdf#page=1)

![p. 1](../evidence/AITurbo-1-p1.png)

[p. 11](../papers/AITurbo.pdf#page=11)

![p. 11](../evidence/AITurbo-2-p11.png)

[p. 11](../papers/AITurbo.pdf#page=11)

![p. 11](../evidence/AITurbo-3-p11.png)

[p. 11](../papers/AITurbo.pdf#page=11)

![p. 11](../evidence/AITurbo-4-p11.png)

[p. 11](../papers/AITurbo.pdf#page=11)

![p. 11](../evidence/AITurbo-5-p11.png)

[p. 12](../papers/AITurbo.pdf#page=12)

![p. 12](../evidence/AITurbo-6-p12.png)

SHA-256 · `05fa53a11c6a63778361fbbfbc6fe2efb5e50024484d4360c578ce35c5beabee`
