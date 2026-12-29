[Index](../index.en.md) · [中文](Wasabi.zh.md) · Tier 2

# Pod creations fall by less than 98% in two of four comparisons

**Hierarchical Integration of WebAssembly in Serverless for Efficiency and Interoperability**

Mohammadamin Baqershahi, Changyuan Lin, and Visal Saosuo, University of British Columbia; Paul Chen, Huawei Technologies Canada; Mohammad Shahrad, University of British Columbia

[NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/baqershahi) · [Full text](../papers/Wasabi.pdf) · [Published PDF](https://www.usenix.org/system/files/nsdi26-baqershahi.pdf) · [Python](../checks/Wasabi.py)

## Affiliation and source

Page 1 lists Paul Chen at Huawei Technologies Canada.

## Where to look

The Service Time Reduction paragraph in the right column on page 9 reports a reduction of over 98% against the baselines. The upper-right panel of Figure 5 on page 10 labels all five bars with counts.

## Calculation

In legend order, Knative at concurrency 1 and 2, Knative+Wasmedge and Spin have 949, 738, 1073 and 246 creations. Wasabi has 16. Subtracting 16 divided by each baseline from one gives reductions of 98.31%, 97.83%, 98.51% and 93.50%. Even the arithmetic mean baseline of 751.5 gives only 97.87%.

## Implications and limits

All comparisons show large reductions. Only two exceed 98%. These counts alone do not determine service latency or resource usage.

## Page excerpts

[p. 1](../papers/Wasabi.pdf#page=1)

![p. 1](../evidence/Wasabi-1-p1.png)

[p. 9](../papers/Wasabi.pdf#page=9)

![p. 9](../evidence/Wasabi-2-p9.png)

[p. 9](../papers/Wasabi.pdf#page=9)

![p. 9](../evidence/Wasabi-3-p9.png)

[p. 10](../papers/Wasabi.pdf#page=10)

![p. 10](../evidence/Wasabi-4-p10.png)

SHA-256 · `66a059230868c835dbeff0a52ef80e4bcdfb57cf83aaf18b11b334e2320a87e7`
