[Index](../index.en.md) · [中文](HMIMO.zh.md) · Tier 2

# Theorem 2’s binary-array gain exceeds the power budget by about 16.4% at an admissible angle

**Holographic MIMO Multi-Cell Communications**

Kangda Zhi, Tianyu Yang, Shuangyang Li, Yi Song, Tuo Wu, Songyan Xue, Fangzhou Wu, Giuseppe Caire

[IEEE TWC 25 (2026)](https://doi.org/10.1109/twc.2026.3724073) · [Full text](../papers/HMIMO.pdf) · [Source PDF](https://depositonce.tu-berlin.de/bitstreams/133d2bd2-dfeb-43f2-ba60-ee5401bef0d9/download) · [Python](../checks/HMIMO.py)

## Affiliation and source

Page 1 identifies Tianyu Yang, Songyan Xue and Fangzhou Wu with Huawei Technologies Duesseldorf GmbH. This is the IEEE copy hosted at TU Berlin.

## Where to look

See Equations (62), (64), (68) and (72) on PDF page 10 and the parameters of Figure 2 on page 11. Equation (64) requires ‖Qtw‖² ≤ p. The proposed binary design uses w=√(2p/M).

## Calculation

Set M=40, f=28 GHz, Δ=c/(8f), α=0.6 and β=29.56f/10⁹ as in the Figure 2 setup. With c≈3×10⁸ m/s, choose ψ=2π/5. Inverting the definition in Theorem 2 gives sin φ≈0.1886 or φ≈10.87°. For n=m−1 the cosine is positive at residues 0, 1 and 4 modulo 5. Thus 24 of the 40 elements are on. Including the attenuation in Equation (62), the power ratio is (2/40) times the sum of exp(−2αΔn) over these positions, approximately 1.1638.

## Implications and limits

The theorem already labels the SNR approximate. The check concerns the power constraint in (64). Even with full attenuation the stated gain does not guarantee it at every angle. Normalization by actual active power or an angle restriction would be needed. This example does not recreate Figure 2’s sampling or test the multicell experiments.

## Page excerpts

[p. 1](../papers/HMIMO.pdf#page=1)

![p. 1](../evidence/HMIMO-1-p1.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-2-p10.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-3-p10.png)

[p. 10](../papers/HMIMO.pdf#page=10)

![p. 10](../evidence/HMIMO-4-p10.png)

[p. 11](../papers/HMIMO.pdf#page=11)

![p. 11](../evidence/HMIMO-5-p11.png)

SHA-256 · `1d3201a95df67f6b737b2eb838292f1c5f7cf790e45c60e45b4c0879d5099b49`
