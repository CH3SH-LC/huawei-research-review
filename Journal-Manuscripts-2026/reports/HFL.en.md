[Index](../index.en.md) · [中文](HFL.zh.md) · Tier 3

# The gradient symbol drops out of Equations (31) and (32)

**Hierarchical Federated Learning in Device-to-Device Networks With Learning-Topology Co-Optimization**

Mengfan Wu, Mate Boban, Falko Dressler

[IEEE TMC 25(8), 12488–12505 (2026) · author copy](https://doi.org/10.1109/tmc.2026.3673393) · [Full text](../papers/HFL.pdf) · [Source PDF](https://www.tkn.tu-berlin.de/bib/wu2026hierarchical/wu2026hierarchical.pdf) · [Python](../checks/HFL.py)

[Crossref](https://api.crossref.org/works/10.1109/tmc.2026.3673393)

## Affiliation and source

The TU Berlin manuscript lists Mengfan Wu and Mate Boban with the Munich Research Center of Huawei Technologies Duesseldorf GmbH. The journal typesetting has not been verified.

## Where to look

See Assumptions 4.1–4.5 on page 8, Equation (11) on page 9 and Equations (30–32) on page 23. Equations (30) and (11) average the squared gradient norm. In (31) and (32) the norm instead contains the loss itself.

## Calculation

Set every sample loss to 2. Zero gradients satisfy smoothness and the gradient bound with G=1. Sampling noise and all gradient gaps vanish. For one round the maximum and minimum positive weights coincide. Choose any admissible positive step size. Initial and final losses coincide, so the printed Equation (32) reads 4 ≤ 4/3. Restoring the gradient yields 0 ≤ 4/3.

## Implications and limits

The surrounding equations identify the intended quantity. This is a typesetting omission with a mathematical consequence. The example does not contradict the gradient bound in the main text or address experimental results.

## Page excerpts

[p. 1](../papers/HFL.pdf#page=1)

![p. 1](../evidence/HFL-1-p1.png)

[p. 8](../papers/HFL.pdf#page=8)

![p. 8](../evidence/HFL-2-p8.png)

[p. 8](../papers/HFL.pdf#page=8)

![p. 8](../evidence/HFL-3-p8.png)

[p. 9](../papers/HFL.pdf#page=9)

![p. 9](../evidence/HFL-4-p9.png)

[p. 23](../papers/HFL.pdf#page=23)

![p. 23](../evidence/HFL-5-p23.png)

SHA-256 · `4893d8bf6f8659060cd5378b6299bde30914364a38c1f5c2051fdc7554ad48e1`
