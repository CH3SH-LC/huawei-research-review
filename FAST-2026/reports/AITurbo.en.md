[Index](../index.en.md) · [中文](AITurbo.zh.md) · Tier 2

# Without ZeRO at 38B, AITurbo wastes more XPU time than the paper’s Gemini baseline

**Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations**

Yingyi Hao, Ting Yao, Xingda Wei, Dingyan Zhang, Tianle Sun, Yiwen Zhang, Zhiyong Fu, Huatao Wu, Rong Chen

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/hao) · [Full text](../papers/AITurbo.pdf) · [Published PDF](https://www.usenix.org/system/files/fast26-hao.pdf) · [Python](../checks/AITurbo.py)

## Affiliation and source

Page 1 lists Ting Yao, Yiwen Zhang, Zhiyong Fu and Huatao Wu at Huawei Cloud.

## Where to look

In Section 5.1 on page 11 the Wasted XPU time paragraph cites Figure 16 on page 12 for consistent reductions against other baselines. Figures 13 and 16 both put 38B and 38B w/ ZeRO in the last two groups.

## Calculation

In the penultimate group the blue Gemini bar in Figure 16 is 2.0% and the green AITurbo bar is 2.1%, a disadvantage of 0.1 percentage point for AITurbo. The corresponding checkpoint times in Figure 13 are 9 and 10 seconds. In the final group with ZeRO the order reverses at 3.4% versus 3.3%. Across the six labeled groups AITurbo has lower waste in five and higher waste in one.

## Implications and limits

The exception limits the claim of consistent superiority. The comparison is specific to the authors’ Megatron implementation of the main Gemini techniques. Figure 16 uses a formula for failure rate and checkpoint frequency. No system was rerun.

## Page excerpts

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
