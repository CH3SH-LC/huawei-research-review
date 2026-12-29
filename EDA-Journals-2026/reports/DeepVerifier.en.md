[Index](../index.en.md) · [中文](DeepVerifier.zh.md) · Tier 2

# Equation (8) gives equal weight to correct and incorrect tokens

**DeepVerifier: Learning to Update Test Sequences for Coverage-Guided Verification**

Yuntao Lu, Chen Bai, Yuxuan Zhao, Ziyue Zheng, Yangdi Lyu, Mingyu Liu, Bei Yu

[ACM TODAES 31(4), 70 (2026)](https://doi.org/10.1145/3721133) · [Full text](../papers/DeepVerifier.pdf) · [Source PDF](https://www.cse.cuhk.edu.hk/~byu/papers/J165-TODAES2026-DeepVerifier.pdf) · [Python](../checks/DeepVerifier.py)

## Affiliation and source

Page 1 lists Mingyu Liu at Huawei Technologies Co Ltd, Wuhan. The copy hosted at CUHK carries ACM pagination.

## Where to look

See Equation (8) on PDF page 13 and the opening of page 14. The sum runs over all c from 1 to the vocabulary size.

## Calculation

Consider one position, two tokens, and target 1. The printed loss is −ln p₁ − ln p₂. Swapping (0.9, 0.1) for (0.1, 0.9) leaves it at 2.408. A uniform prediction scores better at 1.386. Indeed p₁p₂ is at most 1/4 when the probabilities sum to one, so the uniform prediction minimizes the loss. Scoring the target alone gives 0.105 and 2.303 for the original pair.

## Implications and limits

Neither line of the equation selects the target class. A prefix may affect the distribution but is identical in these examples. This objective cannot reward putting mass on the correct next token. The implementation might use standard cross-entropy, so the example does not establish a training error.

## Page excerpts

[p. 1](../papers/DeepVerifier.pdf#page=1)

![p. 1](../evidence/DeepVerifier-1-p1.png)

[p. 13](../papers/DeepVerifier.pdf#page=13)

![p. 13](../evidence/DeepVerifier-2-p13.png)

[p. 14](../papers/DeepVerifier.pdf#page=14)

![p. 14](../evidence/DeepVerifier-3-p14.png)

SHA-256 · `8c9f40d1f01c43688afe1366b69cb3523fee661e24fe5682cc9bdd784bb8294a`
