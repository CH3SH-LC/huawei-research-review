[Index](../index.en.md) · [中文](RealisticTritonBench.zh.md) · Tier 2

# The mean new-kernel patch application rate in Table 4 is about 1.21 percentage points too high

**RealisticTritonBench: A Benchmark for Triton-Kernel Generation in Real-World AI Frameworks**

Jinjun Huang, Zhongzhen Wen, Tongtong Xu, Meng Yan, Xin Xia, Zhongxin Liu

[ASE 2026 · pp. 2037–2049](https://doi.org/10.1145/3832783.3837457) · [Full text](../papers/RealisticTritonBench.pdf) · [Source PDF](https://yanmeng.github.io/papers/ASE262.pdf) · [Python](../checks/RealisticTritonBench.py)

[同题版本 / Related version · arXiv:2608.12004v1](https://arxiv.org/abs/2608.12004v1)

## Affiliation and source

Page 1 lists Tongtong Xu at Huawei’s Software Engineering Application Technology Laboratory. This author-hosted ASE 2026 copy carries proceedings pages 2037–2049. The same summary appears on page 9 of arXiv:2608.12004v1. The work is counted once.

## Where to look

Page 6 defines Applied as the rate of successful patch application. Page 8 gives 11 new-kernel tasks. The New-kernel block in Table 4 on page 9 reports a mean of 93.94% for five models.

## Calculation

The five rates of 81.81%, 90.90%, 90.90%, 100.0% and 100.0% average to 92.722%. Allowing truncation, the closest integer success counts are 9, 10, 10, 11 and 11. Together they give 51/55≈92.727%. More directly, 93.94% implies 51.667 successes. No integer divided by 55 rounds to this percentage at two decimals.

## Implications and limits

Neither the displayed rates nor pooling with equal task counts produces the reported mean. The check concerns patch application only, leaving test pass rates and end-to-end task success unchanged.

## Page excerpts

[p. 1](../papers/RealisticTritonBench.pdf#page=1)

![p. 1](../evidence/RealisticTritonBench-1-p1.png)

[p. 1](../papers/RealisticTritonBench.pdf#page=1)

![p. 1](../evidence/RealisticTritonBench-2-p1.png)

[p. 6](../papers/RealisticTritonBench.pdf#page=6)

![p. 6](../evidence/RealisticTritonBench-3-p6.png)

[p. 6](../papers/RealisticTritonBench.pdf#page=6)

![p. 6](../evidence/RealisticTritonBench-4-p6.png)

[p. 8](../papers/RealisticTritonBench.pdf#page=8)

![p. 8](../evidence/RealisticTritonBench-5-p8.png)

[p. 9](../papers/RealisticTritonBench.pdf#page=9)

![p. 9](../evidence/RealisticTritonBench-6-p9.png)

SHA-256 · `4075a7e23a5e2294b24694dfd7e84782a850d4517418d427da4296112435e05e`
