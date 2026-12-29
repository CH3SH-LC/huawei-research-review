[中文目录](../README.md) · [English index](../index.en.md) · [EMNLP 2026 · Main](https://aclanthology.org/2026.emnlp-main.1151/)

# SpeechEditBench: A Bilingual Multi-Attribute Benchmark for Instruction-Guided Speech Editing

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nemnlp-main.1151.pdf#page=1)　Daxin Tan² · AI Lab, Leibniz Research Center, Huawei

[完整原文 / Full PDF](../originals/Nemnlp-main.1151.pdf)　[p. 5](../originals/Nemnlp-main.1151.pdf#page=5) · [p. 6](../originals/Nemnlp-main.1151.pdf#page=6) · [p. 7](../originals/Nemnlp-main.1151.pdf#page=7) · [p. 14](../originals/Nemnlp-main.1151.pdf#page=14)

[复算代码 / Recalculate](../checks/Nemnlp-main.1151.py) · [核验方法 / Verification](../VERIFY.md)

## Ming-UniAudio 内容编辑成功率与 600 条样本的直接计数不符

第 14 页表 8 列出 600 条内容编辑样本，两种语言各 300 条，每种编辑操作每种语言各 100 条。按第 5 页的目标片段判断和第 6 页表 2 的联合成功率，第 7 页重述的 76.46% 无法由每条一次的二元计数得到。458 和 459 条通过分别为 76.33% 和 76.50%。

六组样本数相同，按六组等权平均未经舍入的比例也不会消除该差距。若使用有效输出子集或重复生成，需要给出分母。这一检查不能据此改判模型优劣。

## Ming-UniAudio content success does not map to a count out of 600

Table 8 on p. 14 lists 600 content edits, 300 per language and 100 per language and operation. Under one binary target-span decision per sample as described on p. 5, Table 2 on p. 6 gives 76.46% joint success, repeated on p. 7. The adjacent counts 458 and 459 yield 76.33% and 76.50%.

The six equally sized groups give the same result if unrounded rates are averaged equally. A subset of valid outputs or repeated generations would require denominators. This check cannot revise model rankings.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.emnlp.xml) · pp. 26394-26414 · CRC32 adbc332a

---

[ACL Anthology PDF](https://aclanthology.org/2026.emnlp-main.1151.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `13258edf6e3cab7f953f79027c52df9fe65f711fb0815a707e5d02f8cb854a18`
