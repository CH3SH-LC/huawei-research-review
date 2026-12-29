[Index](../index.en.md) · [中文](CCE.zh.md) · Tier 1

# The static approximation factor can fall below one, and Theorem 4 cannot rule out a linear competitive ratio

**Best of both worlds: contextual feature explanation**

Shuai An, Yang Cao, Jia Li, Yidong Li

[The VLDB Journal 35, 48 (2026) · Peer reviewed version](https://doi.org/10.1007/s00778-026-00998-0) · [Full text](../papers/CCE.pdf) · [Source PDF](https://www.pure.ed.ac.uk/ws/files/693706711/AnEtalVLDBJournal2026BestofBothWorlds.pdf) · [Python](../checks/CCE.py)

[Springer Nature](https://link.springer.com/article/10.1007/s00778-026-00998-0)

## Affiliation and source

The University of Edinburgh cover identifies this as the peer reviewed version. PDF page 2 lists Jia Li at Edinburgh Research Center, Central Software Institute, Huawei, UK. The publisher record confirms the volume and article number. The checks apply only to this deposit. Page numbers include the cover.

## Where to look

Page 4 introduces the size guarantee. Page 7 defines α-conformity. On at least an α fraction of the context, agreeing with the target on the selected features must imply the same prediction. Page 9 defines p-boundedness and states Theorem 2(1). Lemma 3(1) on page 10 applies it to SRK. Page 11 defines the online problem and competitiveness and states Theorem 4. Algorithm 2 on page 12 and the proof on page 13 specify an initialization parameter.

## Calculation

**Static case.** Use two objects (0,0) and (1,1) labeled 0 and 1, with the first as target and α=1. The empty key fails. Either single feature is a valid relative key, so the minimum size is one. The stated guarantee bounds the returned size by ln(α|I|) times the size of any other valid key. Here ln 2≈0.693. Even an optimal singleton compared with the other singleton would require 1≤0.693…. No algorithm can meet this bound. The same example scales to m≥2 objects (j,j) for 0≤j<m. Give only the target j=0 label 0, all others label 1, and set α=2/m.

**Online case.** Theorem 4 rules out any deterministic O(n)-competitive algorithm even for α=1, where n counts features. Fix a deterministic prediction function. Return the empty key until an object with a prediction different from the target arrives. From that arrival onward, return all n features. Both stages preserve conformity and the keys only grow. Full feature agreement implies equal predictions, as page 2 also observes. Initially the returned size is zero. Once an opposing prediction arrives it remains in the context, so every feasible offline key has size at least one. Thus |E|≤n·OPT at every prefix, even when OPT=0. If keys must instead be nonempty, always selecting all features gives the same n bound under that convention.

The proof’s n versus one comparison is compatible with a linear ratio. Replacing big O with little o would rule out sublinear ratios, which this argument does not refute. Separately, the text below Algorithm 2 and the proof on page 13 ask for the largest integer k satisfying 2⁻ᵏ<1/n. Whenever k satisfies it, so does k+1. No largest integer exists.

## Implications and limits

The first two discrepancies affect the static approximation guarantee and the online lower bound. A floor on the factor, restricted parameters or a change of asymptotic order would require a revised statement. This check does not rule out other logarithmic guarantees or expected bounds for randomized methods, or assess empirical performance. The typeset full text was unavailable, so the findings cannot be extended to that version.

## Page excerpts

[p. 2](../papers/CCE.pdf#page=2)

![p. 2](../evidence/CCE-1-p2.png)

[p. 1](../papers/CCE.pdf#page=1)

![p. 1](../evidence/CCE-2-p1.png)

[p. 2](../papers/CCE.pdf#page=2)

![p. 2](../evidence/CCE-3-p2.png)

[p. 4](../papers/CCE.pdf#page=4)

![p. 4](../evidence/CCE-4-p4.png)

[p. 7](../papers/CCE.pdf#page=7)

![p. 7](../evidence/CCE-5-p7.png)

[p. 9](../papers/CCE.pdf#page=9)

![p. 9](../evidence/CCE-6-p9.png)

[p. 10](../papers/CCE.pdf#page=10)

![p. 10](../evidence/CCE-7-p10.png)

[p. 11](../papers/CCE.pdf#page=11)

![p. 11](../evidence/CCE-8-p11.png)

[p. 12](../papers/CCE.pdf#page=12)

![p. 12](../evidence/CCE-9-p12.png)

[p. 13](../papers/CCE.pdf#page=13)

![p. 13](../evidence/CCE-10-p13.png)

SHA-256 · `cc33b918b04c8f4cd35f551195605ed487366f72648711f3c035a5c44c8098b9`
