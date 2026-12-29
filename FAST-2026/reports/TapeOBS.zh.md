[返回目录](../README.md) · [English](TapeOBS.en.md) · 二级

# 换带算例中，80 秒乘以 360 MB/s 应为 28.8 GB

**Cost-efficient Archive Cloud Storage with Tape: Design and Deployment**

Qing Wang, Fan Yang, Qiang Liu, Geng Xiao, Yongpeng Chen, Hao Lan, Leiming Chen, Bangzhu Chen, Chenrui Liu, Pingchang Bai, Bin Huang, Zigan Luo, Mingyu Xie, Yu Wang, Youyou Lu, Huatao Wu, Jiwu Shu

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/wang) · [完整原件](../papers/TapeOBS.pdf) · [出版方原文](https://www.usenix.org/system/files/fast26-wang.pdf) · [Python](../checks/TapeOBS.py)

## 署名与出处

第 1 页列 Fan Yang、Qiang Liu 和 Geng Xiao 等人的单位为 Huawei Cloud。

## 原文定位

第 5 页表 2 给出每台驱动器带宽 360 MB/s。第 7 页 §4.1 说明每次换带约需 80 秒，并把 23.2 GB 写成这两项的乘积，称每连续访问这么多数据换一次带会使有效带宽减半。

## 核算

按算例将传输和换带时间相加。传输 t 秒后换带 80 秒，有效带宽占比为 t/(t+80)。减半需要 t=80，传输量为 28,800 MB，即十进制 28.8 GB。即使按每 1024 MB 折为一个大单位，也得 28.125。按十进制计算，23.2 GB 仅够传输约 64.44 秒，有效带宽约为额定值的 44.62%。

## 影响与边界

该差异影响减半算例中的连续访问量。换带本身约为 80 秒，实际值可变。这里仅检查文中明写的乘法和按该时间推算的比例，不评估实机带宽。

## 原页摘图

[p. 1](../papers/TapeOBS.pdf#page=1)

![p. 1](../evidence/TapeOBS-1-p1.png)

[p. 5](../papers/TapeOBS.pdf#page=5)

![p. 5](../evidence/TapeOBS-2-p5.png)

[p. 7](../papers/TapeOBS.pdf#page=7)

![p. 7](../evidence/TapeOBS-3-p7.png)

SHA-256 · `e6835204002dc5adf7d6079a6f63998324a8a48032a65ea61e722ceb0ac52c3a`
