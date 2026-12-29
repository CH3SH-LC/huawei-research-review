[Index](../index.en.md) · [中文](FedBNR.zh.md) · Tier 2

# Theorem 3.5 bounds a certain event by less than 6.85%

**FedBNR: A Fully Global Federated Gaussian Process**

Haolin Yu, Kaiyang Guo, Mahdi Karami, Guojun Zhang, Hongliang Li, Xi Chen, Pascal Poupart

[Machine Learning 115(3), 72 (2026) · author copy](https://doi.org/10.1007/s10994-025-06936-5) · [Full text](../papers/FedBNR.pdf) · [Source PDF](https://cs.uwaterloo.ca/~ppoupart/publications/federated-learning/FedBNR-A-Fully-Global-Federated-Gaussian-Process.pdf) · [Python](../checks/FedBNR.py)

[Crossref](https://api.crossref.org/works/10.1007/s10994-025-06936-5)

## Affiliation and source

Affiliation 3 identifies Kaiyang Guo, Hongliang Li and Xi Chen with Huawei’s Noah’s Ark Lab. This review concerns the manuscript hosted at Waterloo. The publication record is separate. Whether the journal version retains the formula is unknown.

## Where to look

Equations (12–13) on page 8 define the approximation. Page 9 gives Proposition 3.4 and Theorem 3.5. The proof of Theorem 6 on page 30 bounds an individual feature.

## Calculation

Take dimension p=1, degree 1, offset 9, interval [3,6], x=x′=6, m=3 and threshold t=3. The true value is 45. Each draw selects √18 or √72 with equal probability. For the identical inputs the feature product is 18 or 72. Three products sum to 54, 108, 162 or 216. Dividing by m−1 in Equation (13) gives 27, 54, 81 or 108. Dividing by m instead gives 18, 36, 54 or 72. Both lists miss 45 by at least 9, so the probability of error at least 3 is one. Yet v=√72/√18=2 and the asserted bound is 2 exp(−54/16) ≈ 0.06844.

## Implications and limits

The guarantee fails on admissible positive inputs. The feature range ratio is scale invariant whereas the error measures absolute deviations of products. Ordinary sample averaging does not repair the bound. This example leaves the limiting kernel representation and the reported experiments open.

## Page excerpts

[p. 1](../papers/FedBNR.pdf#page=1)

![p. 1](../evidence/FedBNR-1-p1.png)

[p. 8](../papers/FedBNR.pdf#page=8)

![p. 8](../evidence/FedBNR-2-p8.png)

[p. 9](../papers/FedBNR.pdf#page=9)

![p. 9](../evidence/FedBNR-3-p9.png)

[p. 30](../papers/FedBNR.pdf#page=30)

![p. 30](../evidence/FedBNR-4-p30.png)

SHA-256 · `1011f5ae0665cebe6504d2e0a481105ac547a73aa820484d9cc749d8413d9fc5`
