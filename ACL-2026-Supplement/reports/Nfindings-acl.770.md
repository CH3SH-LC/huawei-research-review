[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Findings](https://aclanthology.org/2026.findings-acl.770/)

# CaPEdit: Capability-Preserving Lifelong Knowledge Editing For Language Models

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-acl.770.pdf#page=1)　Zhaocheng Du · Huawei Noah’s Ark Lab

[完整原文 / Full PDF](../originals/Nfindings-acl.770.pdf)　[p. 6](../originals/Nfindings-acl.770.pdf#page=6) · [p. 21](../originals/Nfindings-acl.770.pdf#page=21) · [p. 22](../originals/Nfindings-acl.770.pdf#page=22) · [p. 23](../originals/Nfindings-acl.770.pdf#page=23)

[复算代码 / Recalculate](../checks/Nfindings-acl.770.py) · [核验方法 / Verification](../VERIFY.md)

## 表 13 两个基准值的小数点位置影响 15 行归一化结果

第 6 页表 1 说能力分数相对原模型归一化。第 23 页表 13 的 Origin 行，LaMP-5U 和 LaMP-6U 两个 ROUGE-1 值为 4.69 和 5.25，CaPEdit 行为 0.498 和 0.582。按六列各除以对应基线再等权平均，CaPEdit 为 71.03%，表内与主表均为 103.64%。即使改变权重，按印刷分数算出的最高单项比值也只有 0.174/0.169 ≈ 102.96%。

若将两个基线试改为 0.469 和 0.525，等权均值为 103.59%，且 15 行合计均落在各分项三位小数舍入允许的范围内。这个检验支持小数点误置的解释，无法确认真实未舍入基线。另见第 21 页 C.7.1 的记忆能力引用，实际为第 22 页表 10，表 11 列推理能力。

## Two baseline decimal places affect all 15 normalized rows in Table 13

Table 1 on p. 6 says capabilities are normalized to the original model. The Origin row of Table 13 on p. 23 gives ROUGE-1 values of 4.69 and 5.25 on LaMP-5U and LaMP-6U, versus 0.498 and 0.582 for CaPEdit. The mean of the six ratios is 71.03%, against 103.64% in both tables. Even with different weights, the largest individual ratio from the printed scores is only 0.174/0.169 ≈ 102.96%.

Trying 0.469 and 0.525 as the two baselines gives 103.59% and puts all 15 row totals inside the intervals allowed by three-decimal input rounding. This supports a decimal-place explanation without establishing the original values. Also, Appendix C.7.1 on p. 21 points to Table 11 for memorization, which appears in Table 10 on p. 22. Table 11 covers reasoning.

[原文局部 / PDF p. 23](../originals/Nfindings-acl.770.pdf#page=23)

![PDF p. 23](../figures/Nfindings-acl.770-1.png)

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 15710-15752 · CRC32 672a1e68

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-acl.770.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `9d21c8c7096bf4de2aeb9c911e0a25c71601f71b2ef911850ae2474a57f99b6e`
