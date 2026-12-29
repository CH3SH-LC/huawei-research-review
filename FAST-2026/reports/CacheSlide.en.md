[Index](../index.en.md) · [中文](CacheSlide.zh.md) · Tier 2

# Figure 10 reverses the time-to-first-token comparison with PromptCache

**CacheSlide: Unlocking Cross Position-Aware KV Cache Reuse for Accelerating LLM Serving**

Yang Liu, Yunfei Gu, Liqiang Zhang, Chentao Wu, Guangtao Xue, Jie Li, Minyi Guo, Junhao Hu, Jie Meng

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/liu-yang) · [Full text](../papers/CacheSlide.pdf) · [Published PDF](https://www.usenix.org/system/files/fast26-liu-yang.pdf) · [Python](../checks/CacheSlide.py)

## Affiliation and source

Page 1 lists Jie Meng at Huawei Cloud.

## Where to look

The caption of Figure 10 on page 11 claims a 1.12–2.45-fold reduction in time to first token (TTFT) over PromptCache. The horizontal axis measures seconds. Page 6 defines CKSim as cosine similarity. Lines 13–16 of Algorithm 2 on page 9 and the adjacent text describe the removal rule.

## Calculation

In all nine panels the red star is to the right of the light blue triangle, with longer waiting time and a higher score. In the original 2249×873 bitmap, the midpoints of the two solid-color horizontal spans differ by about 70.5, 20, 51.5, 97, 25, 99.5, 17.5, 10 and 24.5 pixels to the right in row order. Separately, Algorithm 2 interprets CKSim below 0.12 as sufficient convergence. For one head, orthogonal unit vectors have cosine zero and squared distance two yet meet the removal test. Identical unit vectors have cosine one and fail it. The prose also removes the token from S and Sₖ and promotes a single largest-deviation candidate. The pseudocode removes it only from Sₖ, then assigns the complement to Sₖ, which need not preserve its size.

## Implications and limits

The plotted trade-off does not support simultaneous improvements over PromptCache. The threshold and set updates concern the printed rule and explanation. The behavior of the implementation is outside this check.

## Page excerpts

[p. 1](../papers/CacheSlide.pdf#page=1)

![p. 1](../evidence/CacheSlide-1-p1.png)

[p. 11](../papers/CacheSlide.pdf#page=11)

![p. 11](../evidence/CacheSlide-2-p11.png)

[p. 11](../papers/CacheSlide.pdf#page=11)

![p. 11](../evidence/CacheSlide-3-p11.png)

[p. 6](../papers/CacheSlide.pdf#page=6)

![p. 6](../evidence/CacheSlide-4-p6.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-5-p9.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-6-p9.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-7-p9.png)

SHA-256 · `45d679439d68a9ec133dfe386467fe091bbce3330b641a6b03ebe3e8fbaee927`
