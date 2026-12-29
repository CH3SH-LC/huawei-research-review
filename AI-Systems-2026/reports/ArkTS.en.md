[Index](../index.en.md) · [中文](ArkTS.zh.md) · Tier 2

# The designated ArkTS-Test file has one instruction column and no separate reference implementations

**Automating code generation for a new ecosystem: establishing baselines with large language model based code generation for ArkTS and HarmonyOS**

Mehmet Cem Aytekin, Fatma Gizem Çallı, Mustafa Umut Demirezen

[Automated Software Engineering 33(2), 2026 · Research Square v1 (2025)](https://doi.org/10.1007/s10515-026-00599-9) · [Full text](../papers/ArkTS.pdf) · [Source PDF](https://www.researchsquare.com/article/rs-7362986/latest.pdf) · [Python](../checks/ArkTS.py)

[Research Square v1](https://doi.org/10.21203/rs.3.rs-7362986/v1) · [README](https://github.com/cemaytekin/llm-finetuning-arkts/blob/2ee96450843fa43c4b492e2febb6ad8dabfe8433/README.md#L12) · [CSV](https://github.com/cemaytekin/llm-finetuning-arkts/blob/2ee96450843fa43c4b492e2febb6ad8dabfe8433/arkTS_test_data.csv) · [Offline summary](../sources/ArkTS.json)

## Affiliation and source

Research Square page 1 lists Mehmet Cem Aytekin and Mustafa Umut Demirezen at Huawei Turkey R&D Center. The authors follow PDF page 2. This v1 was posted on 4 September 2025. Its cover links the corresponding 2026 publication.

## Where to look

Page 7 describes a natural-language instruction and a reference implementation per entry. Appendix A.1 on pages 31–32 describes complete pairs in the repository. Line 12 of the README at commit 2ee96450843fa43c4b492e2febb6ad8dabfe8433 identifies arkTS_test_data.csv as the file with 100 pairs.

## Calculation

Parsing the CSV gives the sole header instruction and one field in each of the following 100 records. Some prompts may contain snippets but there is no separate per-task reference implementation. The offline summary gives each row width. With a byte-exact copy of the linked CSV, run python checks/ArkTS.py papers/ArkTS.pdf path-to-csv to verify its digest and parse all entries.

## Implications and limits

The paper explicitly withholds answers from the model during generation. That design is compatible with an instruction-only input. The discrepancy concerns the paired data promised to readers for verifying the complexity and scope of reference implementations. The check cannot establish whether references exist elsewhere or were ever exposed to the model.

## Page excerpts

[p. 1](../papers/ArkTS.pdf#page=1)

![p. 1](../evidence/ArkTS-1-p1.png)

[p. 1](../papers/ArkTS.pdf#page=1)

![p. 1](../evidence/ArkTS-2-p1.png)

[p. 7](../papers/ArkTS.pdf#page=7)

![p. 7](../evidence/ArkTS-3-p7.png)

[p. 31](../papers/ArkTS.pdf#page=31)

![p. 31](../evidence/ArkTS-4-p31.png)

[p. 32](../papers/ArkTS.pdf#page=32)

![p. 32](../evidence/ArkTS-5-p32.png)

SHA-256 · `929a204a961cda7cc9d66fbfc6e2382d3a9aa6d2884f29109a9006ded9f5509e`
