[Index](../index.en.md) · [中文](Recurrence.zh.md) · Tier 2

# The merged graph in Lemma 6.7 can miss a new violation between two old events

**Recurrence Sets for Proving Fair Non-termination under Axiomatic Memory Consistency Models**

Thomas Haas, Roland Meyer, Hernán Ponce de León, Andrés Lomelí Garduño

[Proc. ACM Program. Lang. 10(POPL), 45 (January 2026)](https://doi.org/10.1145/3776687) · [Full text](../papers/Recurrence.pdf) · [Source PDF](https://hernanponcedeleon.github.io/pdfs/popl2026.pdf) · [Python](../checks/Recurrence.py)

## Affiliation and source

Page 1 identifies Hernán Ponce de León and Andrés Lomelí Garduño with Huawei Dresden Research Center. This is the ACM copy hosted on an author’s site, pages 45:1 to 45:35.

## Where to look

Pages 4–5 define program order po and the CAT grammar. Page 15 restricts the discussion to monotonic models. Definitions 6.4–6.5 on page 18 collapse past events. Page 19 requires consistency after replay on every consistent concrete history. Page 20 explains partial unfolding of writes. See the instrumentation and Lemma 6.7 on page 21 and the claim of preservation of derived edges on page 32.

## Calculation

Let A=(po ∘ po⁻¹) ∩ (F × F) relate fences with a common successor, composing left to right. Set B=A ∩ id, R=A ∖ B and require R to be empty. R records distinct fences with a shared successor. Event identity is fixed under execution extension, and an existing successor persists. Thus A, B, R and the violation predicate grow monotonically. For the original history page 19 checks only unmarked R. With two successive fences x and y, only x has a successor and R is empty. Append z in the same thread and both (x,y) and (y,x) enter R. Now collapse x and y into ● before appending z. Program order contains just (●,●) and (●,z). There is no new read to trigger unfolding. Marking S={z} yields A=A′={(●,●)} and B=B′=A. Hence R′=(A′ ∖ B) ∪ (A ∖ B′) is empty. If ● does not inherit the fence label, all four intermediate relations are empty and the check still passes.

## Implications and limits

The graph passes while a consistent concrete history becomes inconsistent after extension. Distinctness survives execution extension but can disappear under a many-to-one collapse. We choose no memory-fair relations and no ordinary reads or writes. The F × F guard excludes initialization writes. The example addresses only the consistency implication in the lemma. It does not refute the separate recurrence-set theorem or test tool outputs on specific hardware models.

## Page excerpts

[p. 1](../papers/Recurrence.pdf#page=1)

![p. 1](../evidence/Recurrence-1-p1.png)

[p. 4](../papers/Recurrence.pdf#page=4)

![p. 4](../evidence/Recurrence-2-p4.png)

[p. 5](../papers/Recurrence.pdf#page=5)

![p. 5](../evidence/Recurrence-3-p5.png)

[p. 15](../papers/Recurrence.pdf#page=15)

![p. 15](../evidence/Recurrence-4-p15.png)

[p. 18](../papers/Recurrence.pdf#page=18)

![p. 18](../evidence/Recurrence-5-p18.png)

[p. 18](../papers/Recurrence.pdf#page=18)

![p. 18](../evidence/Recurrence-6-p18.png)

[p. 19](../papers/Recurrence.pdf#page=19)

![p. 19](../evidence/Recurrence-7-p19.png)

[p. 20](../papers/Recurrence.pdf#page=20)

![p. 20](../evidence/Recurrence-8-p20.png)

[p. 21](../papers/Recurrence.pdf#page=21)

![p. 21](../evidence/Recurrence-9-p21.png)

[p. 32](../papers/Recurrence.pdf#page=32)

![p. 32](../evidence/Recurrence-10-p32.png)

SHA-256 · `661c647bb02131646dd0f1172b3adbf6afd8bcfcd389a36c8d3f40bfddd823b7`
