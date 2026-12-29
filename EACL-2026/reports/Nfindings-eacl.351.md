[中文目录](../README.md) · [English index](../index.en.md) · [EACL 2026 · Findings](https://aclanthology.org/2026.findings-eacl.351/)

# Training-Free Text Emotion Tagging via LLM-Based Best-Worst Scaling

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-eacl.351.pdf#page=1)　Lukas Christ¹ · Huawei, The Netherlands

[完整原文 / Full PDF](../originals/Nfindings-eacl.351.pdf)　[p. 7](../originals/Nfindings-eacl.351.pdf#page=7) · [p. 9](../originals/Nfindings-eacl.351.pdf#page=9)

[复算代码 / Recalculate](../checks/Nfindings-eacl.351.py) · [核验方法 / Verification](../VERIFY.md)

## 表 1 的 F1 排名和 AUC 走势与文字解读不符

第 7 页右栏称，7B 和 13B 下 D-I 和 Text-BWS 的 AUC 和 F1 都优于本文方法。表 1 的 7B 原始 F1 依次为 0.1565、0.1369 和 0.2153，重缩放后为 0.2372、0.2594 和 0.2652。两种口径下反而是本文方法的 F1 最高。13B 下 Text-BWS 的 F1 也均低于本文方法。

同页左栏还称所有方法的两项指标都随规模增长。D-I 从 13B 换到 32B，AUC 从 0.8076 降为 0.7801。第 9 页称最大模型的 AUC 胜过基线，表中 Text-BWS 的 0.8123 略高于本文的 0.8119，第 7 页也承认这一点。这里核的是列出的均值次序，未检验显著性，也不质疑 32B 的 F1 与校准优势。

## Table 1 contradicts the F1 ranking and AUC trend in the text

Page 7 says D-I and Text-BWS outperform the proposed method on both AUC and F1 at 7B and 13B. The 7B F1 means in Table 1 are 0.1565, 0.1369 and 0.2153, or 0.2372, 0.2594 and 0.2652 after rescaling. The proposed method leads those three on F1 in both comparisons. It also beats Text-BWS on F1 at 13B with and without rescaling.

The left column claims both metrics improve with scale for every method, yet D-I AUC drops from 0.8076 to 0.7801 between 13B and 32B. The 32B AUC advantage claimed on p. 9 also has an exception acknowledged on p. 7. Text-BWS scores 0.8123 against 0.8119. These are comparisons of means, without a significance claim. The reported 32B F1 and calibration advantages stand.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 6678-6694 · CRC32 a0d3d437

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-eacl.351.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `f5893e9592f28dc1b253cfe222e66eda65b743aa78b336ed52a9033e4b973985`
