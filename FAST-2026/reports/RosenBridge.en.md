[Index](../index.en.md) · [中文](RosenBridge.zh.md) · Tier 2

# The five latencies in Table 1 fall 12.5 microseconds short of the total, and Figure 14 gives a different reduction range

**RosenBridge: A Framework for Enabling Express I/O Paths Across the Virtualization Boundary**

Shi Qiu, Li Wang, Jianqin Yan, Ruofan Xiong, Leping Yang, Xin Yao, Renhai Chen, Gong Zhang, Dongsheng Li, Jiwu Shu, Yiming Zhang

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/qiu) · [Full text](../papers/RosenBridge.pdf) · [Published PDF](https://www.usenix.org/system/files/fast26-qiu.pdf) · [Python](../checks/RosenBridge.py)

## Affiliation and source

Page 1 lists Xin Yao, Renhai Chen and Gong Zhang at Huawei.

## Where to look

Table 1 on page 4 breaks down a 4 KB random read. The Latency paragraph on page 13 cites Figure 14 for a 27.5%–56.4% reduction from virtio-blk to RosenGDS with one thread.

## Calculation

The five times in Table 1 are 7.4, 2.8, 5.1, 3.1 and 4.6 microseconds. They sum to 23.0 against a total of 35.5. The KVM/QEMU entry of 5.1 is only 14.37% of that total, while its row shows 49.6%. Keeping the other four entries and total implies 17.6, about 49.6%. Separately, using the six pairs of labels from 4K to 4M in the left panel of Figure 14 gives 1−RosenGDS/virtio-blk of 52.51%, 42.31%, 40.70%, 27.06%, 26.20% and 32.50%. Allowing 0.05 microseconds of rounding per value still leaves the maximum below 53%.

## Implications and limits

The inferred 17.6 reconciles the total and percentage. Raw records would be needed to confirm the measured value. All six Figure 14 comparisons still show a reduction. These workloads differ, so each check stays within its own table or figure.

## Page excerpts

[p. 1](../papers/RosenBridge.pdf#page=1)

![p. 1](../evidence/RosenBridge-1-p1.png)

[p. 4](../papers/RosenBridge.pdf#page=4)

![p. 4](../evidence/RosenBridge-2-p4.png)

[p. 13](../papers/RosenBridge.pdf#page=13)

![p. 13](../evidence/RosenBridge-3-p13.png)

[p. 13](../papers/RosenBridge.pdf#page=13)

![p. 13](../evidence/RosenBridge-4-p13.png)

SHA-256 · `50976016b8a02c03467219777aa12025b36939db1d5cd0d5b393749bce9beff7`
