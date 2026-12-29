[Index](../index.en.md) · [中文](v19-p4209-zhang.zh.md) · Tier 2

# Bank workload jitter falls at T3, but throughput also drops by about 6.26%

**A Unified Bandwidth Orchestration Framework for Hierarchical Data Storage Systems**

Ji Zhang, Li Liu, André Brinkmann, Giovanni Cherubini, Zhu Xiangyu, Shai Bergman, Ke Zhou

[PVLDB 19(12): 4209 - 4222](https://doi.org/10.14778/3827998.3828027) · [Full text](../papers/v19-p4209-zhang.pdf) · [Published PDF](https://www.vldb.org/pvldb/vol19/p4209-zhang.pdf) · [Python](../checks/v19-p4209-zhang.py)

## Affiliation and source

Page 1 lists Giovanni Cherubini and Shai Bergman among the authors at Huawei Technologies Switzerland. The paper occupies pp. 4209–4222.

## Where to look

At the top right of p. 11 the text pairs a W6-a/T3 jitter drop from 38.6% to 11.2% with no throughput loss. It also claims over 50% jitter reduction across all tiers for W6-c. Compare Mix.+DDA and Mix.+DDA+PASCAL in Table 7 on p. 12.

## Calculation

The W6-a/T3 rows match those jitter values. Throughput falls from 6753.2 to 6330.7 MB/s, a drop of 422.5 MB/s or about 6.256%. Tail latency falls from 21.4 to 16.6 ms. For W6-c/T3, jitter falls from 28.6% to 15.2%, a relative reduction of 46.85%. Even allowing 0.05 percentage points of rounding per entry keeps the reduction below 50%.

## Implications and limits

Both workloads improve in stability. The bank workload pays a throughput cost at this tier, and the inference workload is an exception to the stated range. Other tiers cannot resolve a matched comparison at T3. The point estimates do not establish statistical significance.

## Page excerpts

[p. 1](../papers/v19-p4209-zhang.pdf#page=1)

![p. 1](../evidence/v19-p4209-zhang-1-p1.png)

[p. 11](../papers/v19-p4209-zhang.pdf#page=11)

![p. 11](../evidence/v19-p4209-zhang-2-p11.png)

[p. 12](../papers/v19-p4209-zhang.pdf#page=12)

![p. 12](../evidence/v19-p4209-zhang-3-p12.png)

SHA-256 · `76bdaaaeaf8ff5a945e3e98ad5fd660c48a5fad3f0afcd77398573130591e810`
