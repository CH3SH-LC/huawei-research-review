[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Findings](https://aclanthology.org/2026.findings-acl.706/)

# RIFT: Repurposing Negative Samples via Reward-Informed Fine-Tuning

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-acl.706.pdf#page=1)　Shuqi Liu · Huawei Noah’s Ark Lab

[完整原文 / Full PDF](../originals/Nfindings-acl.706.pdf)　[p. 5](../originals/Nfindings-acl.706.pdf#page=5) · [p. 6](../originals/Nfindings-acl.706.pdf#page=6) · [p. 9](../originals/Nfindings-acl.706.pdf#page=9) · [p. 14](../originals/Nfindings-acl.706.pdf#page=14)

[复算代码 / Recalculate](../checks/Nfindings-acl.706.py) · [核验方法 / Verification](../VERIFY.md)

## 7B 基线 Pass@8 七项平均为 57.54%，两处均写成 50.7%

第 6 页表 3 的 MATH 和 NuminaMath 两部分均列出 Qwen-2.5-Math-7B 的 Base 分项 92.1、83.6、36.4、42.5、30.0、70.0、48.2。等权平均为 57.54，Avg. 均为 50.7。MATH 部分 RIFT 的 67.5 若与此基线比较，差约 9.96 个百分点，按表列合计则为 16.8。第 14 页表 11 中 K = 16 一行的 Pass@3 也有较小差异，分项平均 49.64，表列 49.8，超出共同舍入的 0.1 个百分点容差。

另看第 5、6 页表 2、3 以及第 9 页表 9。在 MATH 训练的 1.5B RFT 模型上，AIME24 的 Mean@8 为 8.8%，Pass@8 为 5.0%。若两者使用同一批八次二元计分，至少答对一次的比例不会低于平均答对率。若两项来自独立生成，需要分开说明。以上差异不直接改变按表中分项比较的 7B RIFT 优势。

## The 7B baseline averages 57.54% on Pass@8 but is printed twice as 50.7%

Both training blocks of Table 3 on p. 6 give 92.1, 83.6, 36.4, 42.5, 30.0, 70.0 and 48.2 for the Qwen-2.5-Math-7B base model. Their mean is 57.54, against 50.7 printed twice. Comparing the MATH-block RIFT score of 67.5 with that mean gives a gap of about 9.96 points versus 16.8 using the printed totals. Table 11 on p. 14 also gives 49.8 for Pass@3 at K = 16 where the seven entries average 49.64, outside the joint 0.1-point rounding allowance.

Tables 2 and 3 on pp. 5–6 and Table 9 on p. 9 give AIME24 Mean@8 of 8.8% and Pass@8 of 5.0% for the 1.5B RFT model trained on MATH. With the same eight binary trials per item, the fraction passing at least once cannot fall below the mean success rate. Independent samples would need clarification. The listed components still favor 7B RIFT over the base model.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 14399-14415 · CRC32 329a4947

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-acl.706.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `3767327d287f5ae3f3828b604fa2c134c01150faa4489d0e7db28430fed8fabe`
