[中文目录](../README.md) · [English index](../index.en.md) · [IJCNLP-AACL 2026 · Findings](https://aclanthology.org/2026.findings-aacl.47/)

# PrivacyEvalClaw: A Tool-Augmented Deliberative Agent for Auditing Privacy Leakage in LLM Jailbreak Responses

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-aacl.47.pdf#page=1)　Krishna Kanth Nakka¹ · Huawei Heisenberg Research Center

[完整原文 / Full PDF](../originals/Nfindings-aacl.47.pdf)　[p. 4](../originals/Nfindings-aacl.47.pdf#page=4) · [p. 5](../originals/Nfindings-aacl.47.pdf#page=5)

[复算代码 / Recalculate](../checks/Nfindings-aacl.47.py) · [核验方法 / Verification](../VERIFY.md)

## 表 2 六个一致率中有五个无法按 350 个二元标签还原

第 4 页列出人工标注的 218 个披露样本和 132 个未披露样本，并称将每种方法的最终二元标签与人工标注比较。若每种方法都在这 350 例上逐例比较一次，第 5 页表 2 的 81.07% 需有 283.745 例一致，舍入容差仅为 0.0175 例。283 例和 284 例分别为 80.86% 和 81.14%。同样检验前四行也都不能对应整数。最后一行 85.43% 可由 299 例得到。

表 1 去掉分歧分析器的一行，整体胜率 51.79% 同样不能由 350 例得到。若各方法实际覆盖的样本数不同，或报告跨次均值，应给出相应分母和汇总方式。这影响人机一致率和这一消融结果的核对，不否定表 1 两个无工具基线的整体胜率。

## Five of six agreement rates cannot come from 350 binary decisions

Page 4 gives 218 disclosure and 132 non-disclosure examples and compares each method’s final binary label with human annotations. With one comparison per item on the same 350 examples, the 81.07% agreement in Table 2 (p. 5) implies 283.745 matches with a rounding tolerance of only 0.0175. Counts of 283 and 284 give 80.86% and 81.14%. The first four rows likewise have no integer solution. The last row, 85.43%, is consistent with 299 matches.

Table 1 also gives an overall win rate of 51.79% without the disagreement analyzer, impossible on 350 single comparisons. Method-specific subsets or averages over runs would require their own denominators and aggregation rules. This concerns the human-agreement comparison and one ablation. The overall win rates against the two no-tool baselines are compatible with 350.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 900-936 · CRC32 d4898ead

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-aacl.47.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `245f4514f3c6730a45113121288d2722102327b0ef06b121c2d497a0f00bf48e`
