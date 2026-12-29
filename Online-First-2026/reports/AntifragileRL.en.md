[Index](../index.en.md) · [中文](AntifragileRL.zh.md) · Tier 2

# Final skewness under supply disruption is 0.54 in Figure 10 and 0.46 in the conclusion

**Antifragile perimeter control: Thriving on disruptions through reinforcement learning**

Linghang Sun, Michail A. Makridis, Alexander Genser, Cristian Axenie, Margherita Grossi, Anastasios Kouvelas

[Reliability Engineering & System Safety 277 (2027), 113194 · online 2026-07-27](https://doi.org/10.1016/j.ress.2026.113194) · [Full text](../papers/AntifragileRL.pdf) · [Source PDF](https://zenodo.org/records/24838197/files/1-s2.0-S0951832026010033-main.pdf) · [Python](../checks/AntifragileRL.py)

## Affiliation and source

Affiliation c lists Margherita Grossi at the Intelligent Cloud Technologies Lab, Huawei Munich Research Center. The Elsevier copy on Zenodo gives 27 July 2026 as its online date and 2027 as its volume year.

## Where to look

Compare the results in the right column of PDF page 11 and Figure 10(c) with the conclusion on page 16. Figure 11 adds a separate uncertainty condition.

## Calculation

The blue endpoint in Figure 10(c) and the results paragraph both give 0.54. The conclusion repeats the three comparator values for MPC, MPC-MHE and baseline RL at 1.04, 0.92 and 0.96, matching the other endpoints, but changes the proposed method to 0.46. The gap from baseline RL therefore changes from 0.96−0.54=0.42 to 0.96−0.46=0.50.

## Implications and limits

Both readings give the proposed method the lowest final skewness of the four. The discrepancy establishes two conflicting endpoints in the article. The original measurement remains undetermined.

## Page excerpts

[p. 1](../papers/AntifragileRL.pdf#page=1)

![p. 1](../evidence/AntifragileRL-1-p1.png)

[p. 1](../papers/AntifragileRL.pdf#page=1)

![p. 1](../evidence/AntifragileRL-2-p1.png)

[p. 11](../papers/AntifragileRL.pdf#page=11)

![p. 11](../evidence/AntifragileRL-3-p11.png)

[p. 11](../papers/AntifragileRL.pdf#page=11)

![p. 11](../evidence/AntifragileRL-4-p11.png)

[p. 16](../papers/AntifragileRL.pdf#page=16)

![p. 16](../evidence/AntifragileRL-5-p16.png)

SHA-256 · `a2f228d1b860592fe10dc13af557a04aab1a84f99cd725297eace450b346224e`
