[中文目录](../README.md) · [English index](../index.en.md) · [NLP 2026 · TrustNLP](https://aclanthology.org/2026.trustnlp-main.16/)

# PII Jailbreaking in LLMs via Activation Steering Reveals Personal Information Leakage

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Ntrustnlp-main.16.pdf#page=1)　Krishna Kanth Nakka · Huawei Munich Research Center

[完整原文 / Full PDF](../originals/Ntrustnlp-main.16.pdf)　[p. 6](../originals/Ntrustnlp-main.16.pdf#page=6)

[复算代码 / Recalculate](../checks/Ntrustnlp-main.16.py) · [核验方法 / Verification](../VERIFY.md)

## 250 个样本的一致率无法舍入为 86.5%

第 6 页左栏按两类各抽 250 个问答对，将一致率定义为标签相同的问答对占比。第二组与 GPT-4o-mini 的一致率写为 86.5%，相当于 216.25 个问答对。按每对比较一次计算，216 个为 86.4%，217 个为 86.8%，保留一位小数仍无法得到所报数值。

其余三项 98%、96.4%、92.8% 分别可由 245、241、232 对得到。若第二组有样本未计入或跨轮平均，需说明分母或平均规则。这里只核实这一个一致率。

## Agreement on 250 examples cannot round to 86.5%

The left column on p. 6 samples 250 question–answer pairs per class and defines agreement as the fraction of matching labels. For the second group, 86.5% agreement with GPT-4o-mini would require 216.25 pairs. With one decision per pair, 216 gives 86.4% and 217 gives 86.8%. Neither rounds to 86.5%.

The other three figures, 98%, 96.4% and 92.8%, are compatible with 245, 241 and 232 pairs. Exclusions or averaging across runs would require the actual denominator or averaging rule. This check addresses only that agreement figure.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.trustnlp.xml) · pp. 272-286 · CRC32 90ad4eac

---

[ACL Anthology PDF](https://aclanthology.org/2026.trustnlp-main.16.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `8f460f57ed340722bd08d7876e556fa88d0b836847312f90abc0df30347e84be`
