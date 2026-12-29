[Index](../index.en.md) · [中文](v19-p3969-gubner.zh.md) · Tier 2

# Total times for the same 22 queries imply an 11.46× speedup versus 9× in the text

**Hermes at Scale: Powering Distributed Queries with a Unified Memory Fabric**

Tim Gubner, Matheus Nerone, Diego Tomé, Vitor Oliveira, Rune Humborstad, Manyi Lu

[PVLDB 19(12): 3969 - 3981](https://doi.org/10.14778/3827998.3828009) · [Full text](../papers/v19-p3969-gubner.pdf) · [Published PDF](https://www.vldb.org/pvldb/vol19/p3969-gubner.pdf) · [Python](../checks/v19-p3969-gubner.py)

## Affiliation and source

Page 1 lists Tim Gubner and Matheus Nerone among the authors at Huawei Europe. The paper occupies pp. 3969–3981.

## Where to look

Table 2 on p. 10 and Open-Source Systems on p. 11 report 22 warm-cache TPC-H SF100 queries on four nodes. The SparkSQL comparison explicitly uses total time. The subsequent TiFlash comparison states an overall speedup of 9×.

## Calculation

Summing the times gives 6.80 seconds for Hermes and 77.93 seconds for TiFlash, matching both totals. The ratio is 11.4603. Allowing 0.005 seconds for rounding in each total leaves a ratio between 11.45 and 11.48. Arithmetic and geometric means of the individual speedups are 12.63 and 7.43. Neither reproduces 9. The table’s total-row factor of 12 also differs from the nearest integer to the ratio of displayed totals.

## Implications and limits

The speedup using the adjacent comparison’s total-time convention exceeds 9×. Hermes remains faster. A different weighting or another run would require identification. These calculations make no assumptions about unreported timings.

## Page excerpts

[p. 1](../papers/v19-p3969-gubner.pdf#page=1)

![p. 1](../evidence/v19-p3969-gubner-1-p1.png)

[p. 10](../papers/v19-p3969-gubner.pdf#page=10)

![p. 10](../evidence/v19-p3969-gubner-2-p10.png)

[p. 11](../papers/v19-p3969-gubner.pdf#page=11)

![p. 11](../evidence/v19-p3969-gubner-3-p11.png)

SHA-256 · `b15f793f289a7ef893db2e2a8b8394f2fc0a64a6755a41b9e065e1fb3bd0d158`
