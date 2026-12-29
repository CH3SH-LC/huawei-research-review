[中文目录](../README.md) · [English index](../index.en.md) · [EMNLP 2026 · Findings](https://aclanthology.org/2026.findings-emnlp.1938/)

# One-Token Rollout: Guiding Supervised Fine-Tuning of LLMs with Policy Gradient

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-emnlp.1938.pdf#page=1)　Shoubo Hu² · Noah’s Ark Lab, Huawei

[完整原文 / Full PDF](../originals/Nfindings-emnlp.1938.pdf)　[p. 5](../originals/Nfindings-emnlp.1938.pdf#page=5) · [p. 6](../originals/Nfindings-emnlp.1938.pdf#page=6) · [p. 7](../originals/Nfindings-emnlp.1938.pdf#page=7)

[复算代码 / Recalculate](../checks/Nfindings-emnlp.1938.py) · [核验方法 / Verification](../VERIFY.md)

## 表 2 有八项 SFT 域外成绩低于基线，正文只计七项

第 7 页左栏用低于基础模型的次数比较知识保留，给出 SFT 七项、OTR 五项。按第 6 页表 2 的表注，对每个模型逐列与本组 Base 比较，剔除两个平均列。SFT 在五组的降分次数依次为 2、1、2、2、1，合计八项。OTR 依次为 2、1、0、2、0，合计五项。

只算前四组时恰好得到七比五。最后一组 Olmo3-7B 的 MBPP+ 从 54.20 降到 51.00，表中有 † 标记。第 5 页将该模型列入实验，第 7 页没有注明排除它。若采用子集应说明范围。全表结果仍是 OTR 较少降分，差距由两项变为三项。

## Eight SFT out-of-domain scores fall below baseline, while the text counts seven

Page 7 compares knowledge retention by counting scores below the base model and gives seven for SFT and five for OTR. Apply the caption of Table 2 (p. 6) within each model, excluding both average columns. SFT has 2, 1, 2, 2 and 1 declines in order, totaling eight. OTR has 2, 1, 0, 2 and 0, totaling five.

The first four groups alone give seven versus five. In the final group, Olmo3-7B drops from 54.20 to 51.00 on MBPP+ under SFT, marked with a dagger. Page 5 includes this model and p. 7 states no exclusion. A subset analysis would need to identify its scope. The full table still favors OTR on this count, with a gap of three instead of two.

[原文局部 / PDF p. 6](../originals/Nfindings-emnlp.1938.pdf#page=6)

![PDF p. 6](../figures/Nfindings-emnlp.1938-1.png)

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 41341-41353 · CRC32 9b5c0eaa

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-emnlp.1938.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `abe73720bb8dfbd3bea3d64916f02b7066d47643c303c9501b6cfd04ad4f7c37`
