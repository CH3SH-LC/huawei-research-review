[Index](../index.en.md) · [中文](AsyncDFL.zh.md) · Tier 2

# No full model can finish inside the stated seven-step static prediction window

**Stabilizing Asynchronous Decentralized Federated Learning via Representation Decoupling**

Mengfan Wu, Mate Boban, Falko Dressler

[IEEE Internet of Things Journal (2026) · author copy](https://doi.org/10.1109/jiot.2026.3759080) · [Full text](../papers/AsyncDFL.pdf) · [Source PDF](https://www.tkn.tu-berlin.de/bib/wu2026stabilizing/wu2026stabilizing.pdf) · [Python](../checks/AsyncDFL.py)

[Crossref](https://api.crossref.org/works/10.1109/jiot.2026.3759080)

## Affiliation and source

The TU Berlin manuscript lists Mate Boban at the Heisenberg Research Center of Huawei Technologies Duesseldorf GmbH. The DOI identifies the corresponding publication. Whether the journal version uses this formula is unverified.

## Where to look

Page 5, lower right, selects a recipient by predicted completion time. Page 6 describes the remaining transmission counter. Table III on page 8 lists the static capacity, model size and prediction horizon.

## Calculation

The search covers t through t+Tpred−1. Each static candidate link transfers 1.5 units per step, giving 10.5 in seven steps for a size-15 model. No candidate has a feasible completion time. Even counting an eighth step would give only 12. The first possible completion is step ten, at t+9.

## Implications and limits

The issue arises at recipient selection. Once a recipient is chosen, the counter can continue beyond the prediction window. An implementation could extrapolate capacity or assign infinity to every incomplete transfer and break the tie. The displayed rule leaves that choice open. This does not show that actual simulated transfers failed.

## Page excerpts

[p. 1](../papers/AsyncDFL.pdf#page=1)

![p. 1](../evidence/AsyncDFL-1-p1.png)

[p. 5](../papers/AsyncDFL.pdf#page=5)

![p. 5](../evidence/AsyncDFL-2-p5.png)

[p. 6](../papers/AsyncDFL.pdf#page=6)

![p. 6](../evidence/AsyncDFL-3-p6.png)

[p. 8](../papers/AsyncDFL.pdf#page=8)

![p. 8](../evidence/AsyncDFL-4-p8.png)

SHA-256 · `f9b291f4285309166b070666d6ca76fb0b377d39bdd78e1264b71ff0467ec43c`
