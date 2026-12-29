[Index](../index.en.md) · [中文](Blink.zh.md) · Tier 2

# Four mean jank counts in Table 1 are incompatible with ten equally weighted runs

**When Sampling Lies: Trustworthy Performance Profiling for Flat Workloads with Blink (Operational Systems)**

Rishikesh Devsot, YScope; ChenXing Yang and Yi Fan Yu, YScope and University of Toronto; Prabhdeep Singh Soni, Afshin Arefi, Bryan Chan, and Reza Azimi, Huawei Technologies Canada; Ding Yuan, YScope and University of Toronto

[OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/devsot) · [Full text](../papers/Blink.pdf) · [Published PDF](https://www.usenix.org/system/files/osdi26-devsot.pdf) · [Python](../checks/Blink.py)

## Affiliation and source

Page 1 lists Prabhdeep Singh Soni, Afshin Arefi, Bryan Chan and Reza Azimi at Huawei Technologies Canada.

## Where to look

Page 3 gives ten runs as the default for averages. Section 4.2 on page 9 explicitly assigns ten C/LPV runs to Table 1. Baseline and Blink show Jank4 means of 0.63 and 0.38, and Jank5 means of 1.75 and 0.75.

## Calculation

Each run contributes an integer count. A simple mean of ten must be a multiple of 0.1 and therefore end in zero at two decimal places. All four entries fail this test. For an arithmetic illustration with eight runs, take totals across Jank0 through Jank5 of 1471, 548, 113, 113, 5 and 14 for Baseline, and 1494, 634, 116, 81, 3 and 6 for Blink. Rounding to the displayed precision reproduces the component means, total frames and percentages together.

## Implications and limits

Eight is a compatible denominator, not an estimate of the actual number of runs. Prior normalization, exclusions or unequal weights would need to be specified for reproduction. No conclusion about performance or data provenance follows.

## Page excerpts

[p. 1](../papers/Blink.pdf#page=1)

![p. 1](../evidence/Blink-1-p1.png)

[p. 3](../papers/Blink.pdf#page=3)

![p. 3](../evidence/Blink-2-p3.png)

[p. 9](../papers/Blink.pdf#page=9)

![p. 9](../evidence/Blink-3-p9.png)

SHA-256 · `48b8dd87850304107ff3414c31d1856b6fa9db0b763cd61f6e342b7d2801da6e`
