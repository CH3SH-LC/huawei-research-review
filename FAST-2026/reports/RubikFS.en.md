[Index](../index.en.md) · [中文](RubikFS.zh.md) · Tier 2

# All six total image build time reductions fall below the stated lower bound

**Towards Condensed and Efficient Read-Only File System via Sort-Enhanced Compression**

Hao Huang, Yifeng Zhang, Yanqi Pan, Wen Xia, Xiangyu Zou, Darong Yang, Jubin Zhong, Hua Liao

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/huang) · [Full text](../papers/RubikFS.pdf) · [Published PDF](https://www.usenix.org/system/files/fast26-huang.pdf) · [Python](../checks/RubikFS.py)

## Affiliation and source

Page 1 lists Jubin Zhong and Hua Liao at Huawei Technologies Co., Ltd.

## Where to look

The Image generation time paragraph in Section 7 on page 14 gives a reduction of 21.97%–74.39% and cites Table 3 on page 12. No Sort is the base time in seconds. No Grouper and RubikFS show signed changes relative to it.

## Calculation

Call the three columns B, N and R. Adding grouping saves (N−R)/(B+N) of total ungrouped time. For Yocto the change from 84.73+16.44=101.17 seconds to 84.73+4.21=88.94 seconds saves 12.09%. Counting only added time gives (16.44−4.21)/16.44≈74.39%. The same overhead calculation gives 21.97% for Harm-3518. In table order the total reductions are 2.48%, 17.63%, 12.91%, 6.27%, 12.09% and 4.29%, retaining both negative adjustments for Harm-3861.

## Implications and limits

All six builds benefit from grouping. The published range describes reductions in positive overhead and overstates savings for the complete image build. The calculation does not assess runtime read performance.

## Page excerpts

[p. 1](../papers/RubikFS.pdf#page=1)

![p. 1](../evidence/RubikFS-1-p1.png)

[p. 12](../papers/RubikFS.pdf#page=12)

![p. 12](../evidence/RubikFS-2-p12.png)

[p. 14](../papers/RubikFS.pdf#page=14)

![p. 14](../evidence/RubikFS-3-p14.png)

SHA-256 · `223941d786238df1888b79f925ea94a98c524f234d9077397e1d0f5a70a0c187`
