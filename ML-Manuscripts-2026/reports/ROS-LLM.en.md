[Index](../index.en.md) · [中文](ROS-LLM.zh.md) · Tier 2

# Equation (5) minimizes return while Algorithm 1 retains the larger return

**ROS-LLM: A Framework for Embodied AI**

Christopher E. Mower, Yuhui Wan, Hongzhan Yu, Antoine Grosnit, Jonas Gonzalez-Billandon, Matthieu Zimmer, Puze Liu, Daniel Palenicek, Davide Tateo, Jan Peters, Kaixian Qu, Mike Zhang, Guowei Lan, Andrei Cramariuc, Cesar Cadena, Marco Hutter, Guangjian Tian, Yuzhen Zhuang, Kun Shao, Xingyue Zhuang, Jianye Hao, Jun Wang, Haitham Bou-Ammar

[Nature Machine Intelligence 8(3), 2026 · Research Square v1 (2025)](https://doi.org/10.1038/s42256-026-01186-z) · [Full text](../papers/ROS-LLM.pdf) · [Source PDF](https://www.researchsquare.com/article/rs-6046846/latest.pdf) · [Python](../checks/ROS-LLM.py)

[Crossref](https://api.crossref.org/works/10.1038/s42256-026-01186-z) · [Research Square v1](https://doi.org/10.21203/rs.3.rs-6046846/v1)

## Affiliation and source

Affiliation 1 on page 3 identifies Christopher E. Mower, Hongzhan Yu and others with Huawei Noah’s Ark Lab, UK. The evidence is Research Square v1 dated 24 April 2025. Page 2 links the 2026 publication. This review uses only the older manuscript and its page 3 title and author list.

## Where to look

PDF page 19 describes maximizing success. Equation (5) on page 28 defines R as expected discounted return and takes an arg min. Lines 2, 5 and 7–9 of Algorithm 1 on page 29 initialize the incumbent to negative infinity and update it for larger R.

## Calculation

Consider two rounds searching candidates with returns {0.2,0.9} and {0.4,0.8}. Solving Equation (5) in each round yields 0.2 and 0.4. Line 7 then retains 0.4. Across the candidates the minimum is 0.2 and the maximum is 0.9. The combined rule attains neither.

## Implications and limits

An inner minimum and an outer maximum could define a separate problem. The text presents Algorithm 1 as solving Equation (5) without stating such a two-level objective. Reading R as a cost still leaves opposite directions. This check cannot establish the actual run settings or the journal wording.

## Page excerpts

[p. 3](../papers/ROS-LLM.pdf#page=3)

![p. 3](../evidence/ROS-LLM-1-p3.png)

[p. 2](../papers/ROS-LLM.pdf#page=2)

![p. 2](../evidence/ROS-LLM-2-p2.png)

[p. 19](../papers/ROS-LLM.pdf#page=19)

![p. 19](../evidence/ROS-LLM-3-p19.png)

[p. 28](../papers/ROS-LLM.pdf#page=28)

![p. 28](../evidence/ROS-LLM-4-p28.png)

[p. 29](../papers/ROS-LLM.pdf#page=29)

![p. 29](../evidence/ROS-LLM-5-p29.png)

SHA-256 · `eab834c307898df7fa2cbf07413cb41b0fbe035613790f1de31bbb4cebcf4e73`
