[Index](../index.en.md) · [中文](TapeOBS.zh.md) · Tier 2

# The tape-switch example gives 23.2 GB for 80 seconds at 360 MB/s, which yields 28.8 GB

**Cost-efficient Archive Cloud Storage with Tape: Design and Deployment**

Qing Wang, Fan Yang, Qiang Liu, Geng Xiao, Yongpeng Chen, Hao Lan, Leiming Chen, Bangzhu Chen, Chenrui Liu, Pingchang Bai, Bin Huang, Zigan Luo, Mingyu Xie, Yu Wang, Youyou Lu, Huatao Wu, Jiwu Shu

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/wang) · [Full text](../papers/TapeOBS.pdf) · [Published PDF](https://www.usenix.org/system/files/fast26-wang.pdf) · [Python](../checks/TapeOBS.py)

## Affiliation and source

Page 1 lists Fan Yang, Qiang Liu and Geng Xiao among the Huawei Cloud authors.

## Where to look

Table 2 on page 5 gives 360 MB/s per drive. Section 4.1 on page 7 describes an approximately 80-second switch, prints 23.2 GB as the product of these inputs and says switching after this much consecutive access halves effective bandwidth.

## Calculation

Adding transfer and switching times as in the example, transferring for t seconds before an 80-second switch gives a bandwidth fraction of t/(t+80). Half requires t=80, or 28,800 MB, equal to 28.8 decimal GB. Even dividing by 1024 gives 28.125. At decimal 23.2 GB, transfer lasts about 64.44 seconds and effective bandwidth is about 44.62% of the nominal rate.

## Implications and limits

This affects the consecutive access volume in the example. Actual switch times can vary around 80 seconds. The check covers the printed multiplication and implied fraction, without estimating hardware performance.

## Page excerpts

[p. 1](../papers/TapeOBS.pdf#page=1)

![p. 1](../evidence/TapeOBS-1-p1.png)

[p. 5](../papers/TapeOBS.pdf#page=5)

![p. 5](../evidence/TapeOBS-2-p5.png)

[p. 7](../papers/TapeOBS.pdf#page=7)

![p. 7](../evidence/TapeOBS-3-p7.png)

SHA-256 · `e6835204002dc5adf7d6079a6f63998324a8a48032a65ea61e722ceb0ac52c3a`
