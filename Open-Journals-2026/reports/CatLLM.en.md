[Index](../index.en.md) · [中文](CatLLM.zh.md) · Tier 3

# Table 1 credits CatLLM with the best F1 and Table 2 marks a decline as a gain

**Multi-Context Concatenation Across Requests for LLMs**

Ziyi Cao, Jingbin Zhang, Shuai Wang, Shaobo Li, Bingquan Liu, Heng Xie

[Axioms 15(5), 303 (2026)](https://doi.org/10.3390/axioms15050303) · [Full text](../papers/CatLLM.pdf) · [Source PDF](https://mdpi-res.com/d_attachment/axioms/axioms-15-00303/article_deploy/axioms-15-00303.pdf) · [Python](../checks/CatLLM.py)

## Affiliation and source

On page 1, superscript 2 connects Jingbin Zhang and Shuai Wang to Huawei Technologies Co., Ltd. Beijing Research Institute. This check uses the Axioms journal PDF from the MDPI resource archive.

## Where to look

The caption of Table 1 on page 11 credits CatLLM with the best F1. The table separately reports ΔAvg./Δ#. The final paragraph on page 10 distinguishes the two metrics. Table 2 reports results for different numbers of concatenations with changes from NoCat.

## Calculation

**Column comparisons.** For Qwen, AllCat versus CatLLM scores 33.34 versus 32.70 and 40.11 versus 33.58 on the two datasets. For Llama the pairs are 21.48 versus 18.30 and 24.12 versus 21.69. All four F1 comparisons favor AllCat. CatLLM leads in the last column at 1.08 versus 0.76 and 0.78 versus 0.66. Page 10 also distinguishes raw performance from the ratio.

**Sign.** The Qwen NoCat baseline for HotpotQA in Table 1 is 32.81. With six contexts Table 2 gives 32.58 with subscript +0.23. Subtracting 32.81 from 32.58 gives −0.23. Combining that with +3.15 in the other column yields (3.15−0.23)/2=1.46, matching the Avg. annotation.

## Implications and limits

The caption misidentifies the winning metric and one change has the opposite sign. The ordering by ΔAvg./Δ# remains intact. No model execution is needed.

## Page excerpts

[p. 1](../papers/CatLLM.pdf#page=1)

![p. 1](../evidence/CatLLM-1-p1.png)

[p. 10](../papers/CatLLM.pdf#page=10)

![p. 10](../evidence/CatLLM-2-p10.png)

[p. 11](../papers/CatLLM.pdf#page=11)

![p. 11](../evidence/CatLLM-3-p11.png)

[p. 11](../papers/CatLLM.pdf#page=11)

![p. 11](../evidence/CatLLM-4-p11.png)

SHA-256 · `71e99fbc7cb2f7a85029fd426e59d1e030c311c64e51965739f8522b16715bee`
