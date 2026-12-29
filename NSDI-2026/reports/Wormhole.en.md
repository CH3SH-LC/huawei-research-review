[Index](../index.en.md) · [中文](Wormhole.zh.md) · Tier 2

# Nine hours to five minutes implies a 108-fold speedup

**Supercharging Packet-level Network Simulation of Large Model Training via Memoization and Fast-Forwarding**

Fei Long, Tsinghua University; Kaihui Gao and Li Chen, Zhongguancun Laboratory; Dan Li and Yiwei Zhang, Tsinghua University; Fei Gui, Zhongguancun Laboratory; Yitao Xing, Wenjia Wei, and Bingyang Liu, Huawei

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/long) · [Full text](../papers/Wormhole.pdf) · [Published PDF](https://www.usenix.org/system/files/nsdi26-long.pdf) · [Python](../checks/Wormhole.py)

## Affiliation and source

Page 1 lists Yitao Xing, Wenjia Wei and Bingyang Liu at Huawei.

## Where to look

See the abstract on page 2, the Speed paragraph near Figure 8 on page 11 and the closing text on page 13. Page 11 explicitly attributes a speedup above 1,000 to the GPT-13B simulation on 128 GPUs going from nine hours to five minutes. Nearby text gives a peak of 1,012 for the combined method.

## Calculation

In minutes, old time divided by new time gives 540/5=108. Even rounding to the nearest hour and minute allows at most 9.5×60/4.5≈126.7. Starting from nine hours, a factor of 1,012 would require a final time near 32 seconds.

## Implications and limits

The stated durations do not support a thousandfold speedup for this example. They alone cannot identify which time or factor is wrong or rule out a separately measured peak. This calculation concerns simulation time.

## Page excerpts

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
