# NSDI 2026 论文核查

[English](index.en.md) · [出版目录](https://www.usenix.org/conference/nsdi26/technical-sessions) · [核验方法](VERIFY.md)

以下核查以 USENIX 论文集正式版为准。页码从 PDF 封面计为第 1 页。收录 5 篇。两项为算法或证明的适用范围问题，两项为数值对照，一项为表格分隔符。

## 二级 · A Fast Solver-Free Algorithm for Traffic Engineering in Large-Scale Data Center Network

[两条路径共用一条链路时，算法 3 可以错过最优分流](reports/SSDO.zh.md)

[PDF](papers/SSDO.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/mao) · [Python](checks/SSDO.py)

## 二级 · PolicyCache: Intra-flow Learning in Congestion Control

[单流时，收敛证明给稳态总速率划出的区间为空](reports/PolicyCache.zh.md)

[PDF](papers/PolicyCache.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/shen) · [Python](checks/PolicyCache.py)

## 二级 · Supercharging Packet-level Network Simulation of Large Model Training via Memoization and Fast-Forwarding

[从 9 小时缩短到 5 分钟，对应 108 倍加速](reports/Wormhole.zh.md)

[PDF](papers/Wormhole.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/long) · [Python](checks/Wormhole.py)

## 二级 · Hierarchical Integration of WebAssembly in Serverless for Efficiency and Interoperability

[四组对照中有两组的 Pod 创建次数降幅不到 98%](reports/Wasabi.zh.md)

[PDF](papers/Wasabi.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/baqershahi) · [Python](checks/Wasabi.py)

## 三级 · DistVS: Large-scale Vector Search with Compute-Memory Disaggregation

[表 3 的 Deep 吞吐量把千位分隔符印成了小数点](reports/DistVS.zh.md)

[PDF](papers/DistVS.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/yin) · [Python](checks/DistVS.py)

