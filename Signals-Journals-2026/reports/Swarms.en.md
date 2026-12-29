[Index](../index.en.md) · [中文](Swarms.zh.md) · Tier 2

# For K simultaneous streams Equation (39) allocates K times the per-element power budget

**Satellite Swarms for Direct-to-Cell Networks: A Distribution–Performance Tradeoff Analysis**

Xavier Artiga, Marius Caus, Ana I. Perez-Neira, Yerassyl Akhmetkaziyev, Malte Schellmann

[IEEE OJ-COMS 7 (2026)](https://doi.org/10.1109/ojcoms.2026.3735123) · [Full text](../papers/Swarms.pdf) · [Source PDF](https://zenodo.org/records/24101166/files/Satellite%20Swarms%20for%20Direct-to-Cell%20Networks:%20A%20Distribution%E2%80%93Performance%20Tradeoff%20Analysis.pdf) · [Python](../checks/Swarms.py)

## Affiliation and source

Affiliation 3 lists Yerassyl Akhmetkaziyev and Malte Schellmann at Huawei Technologies German Research Center. This IEEE copy is archived on Zenodo.

## Where to look

Equation (24) on PDF page 7 counts other streams on the same subcarrier as interference. Page 9 defines transmitter power Pₑ per element. Page 11 gives MRT weights in Equation (39), page 12 defines operation without scheduling, page 13 specifies −4.6 dBW, and page 16 describes a 300-user MRT scenario.

## Calculation

The phase in Equation (39) has unit modulus. For every user and element, each subcarrier weight has squared magnitude Pₑ/Nsc. Summing over Nsc subcarriers gives Pₑ per user. With the power addition in (24) and K simultaneous independent unit-power streams, one element uses KPₑ. At Pₑ=10^(−4.6/10) W≈0.347 W, an unscheduled example with 300 concurrent streams gives about 104 W per element.

## Implications and limits

This calculation is conditional on concurrent operation and the printed normalization. Dividing symbol power by K or MRT weights by √K could restore the common budget. Neither step appears in (24) or (39). With time sharing, K would count only simultaneous streams. The 104 W value is not a measurement from any run. Other beamformers are outside this check.

## Page excerpts

[p. 1](../papers/Swarms.pdf#page=1)

![p. 1](../evidence/Swarms-1-p1.png)

[p. 7](../papers/Swarms.pdf#page=7)

![p. 7](../evidence/Swarms-2-p7.png)

[p. 9](../papers/Swarms.pdf#page=9)

![p. 9](../evidence/Swarms-3-p9.png)

[p. 11](../papers/Swarms.pdf#page=11)

![p. 11](../evidence/Swarms-4-p11.png)

[p. 12](../papers/Swarms.pdf#page=12)

![p. 12](../evidence/Swarms-5-p12.png)

[p. 13](../papers/Swarms.pdf#page=13)

![p. 13](../evidence/Swarms-6-p13.png)

[p. 13](../papers/Swarms.pdf#page=13)

![p. 13](../evidence/Swarms-7-p13.png)

[p. 16](../papers/Swarms.pdf#page=16)

![p. 16](../evidence/Swarms-8-p16.png)

SHA-256 · `88b1e8ba9d664a83cb6dce8e71834b93670b9aaa8e1b27f3c3f2c744bb4dfab8`
