[Index](../index.en.md) · [中文](Metro.zh.md) · Tier 2

# In an eight-site all-to-all exchange the ring cut cannot match the direct transfer time

**Highly Scalable and Low-Latency Optical Network for Distributed Edge-AI Workloads Based on Wavelength and Path Switching in Multiple Metro Optical Rings**

Chengliang Zhang, Yuyang Liu, Qirui Fan, Anxu Zhang, Xiaoli Huo, Junjie Li, Xiang Liu

[Journal of Lightwave Technology 44(22), November 2026](https://doi.org/10.1109/jlt.2026.3705159) · [Full text](../papers/Metro.pdf) · [Source PDF](https://ieeexplore.ieee.org/ielx8/50/11810782/11569890.pdf?arnumber=11569890) · [Python](../checks/Metro.py)

## Affiliation and source

Page 1 lists Qirui Fan and Xiang Liu at Huawei Hong Kong Research Center. The journal PDF is from IEEE Xplore.

## Where to look

Page 3 distinguishes parallel ring lanes from direct lightpaths. Figure 2 on page 4 specifies per-direction segment capacity. Pages 6 and 8 assert equal transfer terms at N=M−1 transceivers per site. Page 7 describes a separate partial-mesh simulation.

## Calculation

Take M=8 and N=7. Each site sends independent d-bit payloads to each other site, with d=V/M. At B bits per second per wavelength, ideal simultaneous direct paths need d/B. Partition the ring into four consecutive sites and the remaining four. Traffic from the first side to the second alone comprises 4×4=16 payloads. There are two outgoing segments, each with seven wavelengths in that direction, so combined capacity is at most 14B. Even perfect pipelining needs at least 16d/(14B), about 14.3% above d/B.

## Implications and limits

The paper calls the estimate first order and ignores queuing and congestion. The cut uses only the depicted link capacities. Its excess time scales with data volume and cannot be absorbed into a fixed latency. The example assumes independent pairwise payloads that cannot be aggregated. It does not refute simulations with different connectivity or traffic.

## Page excerpts

[p. 1](../papers/Metro.pdf#page=1)

![p. 1](../evidence/Metro-1-p1.png)

[p. 3](../papers/Metro.pdf#page=3)

![p. 3](../evidence/Metro-2-p3.png)

[p. 4](../papers/Metro.pdf#page=4)

![p. 4](../evidence/Metro-3-p4.png)

[p. 6](../papers/Metro.pdf#page=6)

![p. 6](../evidence/Metro-4-p6.png)

[p. 6](../papers/Metro.pdf#page=6)

![p. 6](../evidence/Metro-5-p6.png)

[p. 7](../papers/Metro.pdf#page=7)

![p. 7](../evidence/Metro-6-p7.png)

[p. 8](../papers/Metro.pdf#page=8)

![p. 8](../evidence/Metro-7-p8.png)

SHA-256 · `33e6db4520ba3e2c2956c117c70e45a46140a39637d21a1900427d1d02aa127d`
