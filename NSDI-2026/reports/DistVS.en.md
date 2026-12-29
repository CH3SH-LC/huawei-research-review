[Index](../index.en.md) · [中文](DistVS.zh.md) · Tier 3

# Table 3 prints a decimal point in place of a thousands separator for Deep

**DistVS: Large-scale Vector Search with Compute-Memory Disaggregation**

Peiqi Yin, The Chinese University of Hong Kong; Xiao Yan, Wuhan University; Shiyuan Deng, Huawei Cloud; Hui Li, Yifan Zhu, and Xiangyu Zhi, The Chinese University of Hong Kong; Jingqi Mao, Ran Xu, and Wenliang Zhang, Huawei Cloud; James Cheng, The Chinese University of Hong Kong

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/yin) · [Full text](../papers/DistVS.pdf) · [Published PDF](https://www.usenix.org/system/files/nsdi26-yin.pdf) · [Python](../checks/DistVS.py)

## Affiliation and source

Page 1 lists Shiyuan Deng, Jingqi Mao, Ran Xu and Wenliang Zhang at Huawei Cloud.

## Where to look

In Table 3 on page 10 the PipeANN value for Deep reads 9.568. The other entries are 7,638, 10,087, 1047 and 12,815. Section 5.2 reports a mean improvement of 70% over PipeANN. The first throughput panel of Figure 9 on page 11 shows the curve on the scale of thousands of queries per second.

## Calculation

Divide the five DistVS values 14,292, 17,007, 12,962, 2,207 and 17,955 by the corresponding PipeANN entries, average the five ratios and subtract one. Reading the first denominator as 9,568 gives 70.29%, matching the rounded statement. Treating the point as a decimal gives about 1,494 for the first ratio alone and a mean improvement above 29,000%.

## Implications and limits

The issue is limited to the separator. Figure 9 corroborates the scale. No graph coordinates enter the calculation. With 9,568 the reported mean improvement is consistent.

## Page excerpts

[p. 1](../papers/DistVS.pdf#page=1)

![p. 1](../evidence/DistVS-1-p1.png)

[p. 10](../papers/DistVS.pdf#page=10)

![p. 10](../evidence/DistVS-2-p10.png)

[p. 10](../papers/DistVS.pdf#page=10)

![p. 10](../evidence/DistVS-3-p10.png)

[p. 11](../papers/DistVS.pdf#page=11)

![p. 11](../evidence/DistVS-4-p11.png)

SHA-256 · `176a04a1a52005ed30151dcee34607bfc663f939765d3724f03149d7363e7707`
