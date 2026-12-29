[Index](../index.en.md) · [中文](Rebit.zh.md) · Tier 2

# A continuous semigroup passing the explicit tests in (5) can leave the state disk

**Markovian Dynamics of Single-Rebit Open Quantum Systems with Applications to Colour Perception**

Michel Berthier, Gabriel Niebel, Edoardo Provenzi

[International Journal of Theoretical Physics 65, 178 (2026) · HAL v3](https://doi.org/10.1007/s10773-026-06379-1) · [Full text](../papers/Rebit.pdf) · [Source PDF](https://hal.science/hal-05043008v3/document) · [Python](../checks/Rebit.py)

## Affiliation and source

Affiliation 3 on PDF page 2 of hal-05043008v3 lists Gabriel Niebel also with Huawei SASU France. The journal DOI is a bibliographic link.

## Where to look

Equation (1) on page 4 requires squared radius at most one. Pages 5–7 give the conditions in (5) and the semigroup parameters. Equation (42) on page 9 states the remaining inequality. Proposition 5 on page 20 asks for a positive semidefinite matrix.

## Calculation

Take Fₜ(u,v)=(0.75+(u−0.75)exp(−t), v exp(−t/8)) without rotation. The coordinates relative to the fixed point scale exponentially, so composition adds times and F₀ is the identity. For x=exp(−t) the two scales x and x^(1/8) lie in (0,1], and the shift vanishes at zero time. The first three tests in (5) hold. Equation (42) reduces to (9/16)(1−x)²/((1+x)²−x^(1/4)). The tangent bound for the concave fourth root at x=1/16 gives x^(1/4) ≤ 3/8+2x. The denominator is at least 5/8, so the ratio is at most 0.9 for all times. Yet (0.6,0.8) reaches squared radius 1.002155 at t=0.2, outside the state disk.

## Implications and limits

The listed tests in (5) do not suffice for state preservation. Proposition 5 rejects this example. Equation (130) requires α₂₂+α₃₃=1/2, α₁₁+α₃₃=1/16 and α₂₃=−3/16. Nonnegative diagonal entries give α₂₂α₃₃ ≤ 1/32 < α₂₃²=9/256, violating positive semidefiniteness. This challenges equivalence of the criteria without assuming the example is a valid quantum channel.

## Page excerpts

[p. 2](../papers/Rebit.pdf#page=2)

![p. 2](../evidence/Rebit-1-p2.png)

[p. 4](../papers/Rebit.pdf#page=4)

![p. 4](../evidence/Rebit-2-p4.png)

[p. 5](../papers/Rebit.pdf#page=5)

![p. 5](../evidence/Rebit-3-p5.png)

[p. 6](../papers/Rebit.pdf#page=6)

![p. 6](../evidence/Rebit-4-p6.png)

[p. 7](../papers/Rebit.pdf#page=7)

![p. 7](../evidence/Rebit-5-p7.png)

[p. 9](../papers/Rebit.pdf#page=9)

![p. 9](../evidence/Rebit-6-p9.png)

[p. 20](../papers/Rebit.pdf#page=20)

![p. 20](../evidence/Rebit-7-p20.png)

SHA-256 · `3c81d909f725363097fc4d9075d46e74281e26bb6d594d9282bf14330e8b4ba6`
