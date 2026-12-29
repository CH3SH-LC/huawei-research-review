[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Main](https://aclanthology.org/2026.acl-long.1138/)

# Unlocking Multilingual Reasoning Capability of LLMs and LVLMs through Representation Engineering

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nacl-long.1138.pdf#page=1)　Haoyu Ren⁵ · Huawei Technologies Co., Ltd

[完整原文 / Full PDF](../originals/Nacl-long.1138.pdf)　[p. 1](../originals/Nacl-long.1138.pdf#page=1) · [p. 5](../originals/Nacl-long.1138.pdf#page=5) · [p. 6](../originals/Nacl-long.1138.pdf#page=6) · [p. 13](../originals/Nacl-long.1138.pdf#page=13)

[复算代码 / Recalculate](../checks/Nacl-long.1138.py) · [核验方法 / Verification](../VERIFY.md)

## 等权复算 MRRE 得 4.49 个百分点，表 2 另有总分超出分项范围

第 1、6 页给出跨四个基准的非英语平均提升 5.48%。按第 5 页表 1，从每组 MRRE 正确率减去未干预基线，排除英语和语言一致率 LC。6 个模型各测 2 个基准、每组 8 种语言，96 项等权平均得 4.4885 个百分点。每项原始读数保留一位小数，均值的舍入误差上限为 0.1 个百分点。泰语和斯瓦希里语子集为 7.57，与所列 7.54 可由舍入解释。若总体另按样本数加权或按相对变化统计，需要说明算法。

第 5 页表 2 的 LLaVA-Onevision-7B 语言强制行，MMathVerse 五类分数最高为 28.4，Overall 却为 29.3，任何非负加权平均都不能得到。表 1 和第 13 页表 14 中，Qwen2.5-VL 的八个 MRRE MathVista 分数相同，均值 57.70，表 2 给 57.1。按表 1 复算，跨模型平均提升仍为正，差异影响具体幅度。

## Equal weighting gives 4.49 points for MRRE and one Table 2 total exceeds every component

Pages 1 and 6 report a 5.48% average gain over four benchmarks. Subtract each unmodified baseline from MRRE in Table 1 on p. 5, excluding English and LC. Six models, two benchmarks per model and eight languages yield 96 equally weighted differences averaging 4.4885 percentage points. Input rounding can shift this mean by at most 0.1 point. The Thai and Swahili subset gives 7.57, compatible with the reported 7.54 after rounding. Sample weighting or relative gains would need a separate definition.

In Table 2 the five MMathVerse categories for LLaVA-Onevision-7B with language forcing peak at 28.4. No nonnegative weighted mean can reach the reported 29.3. For Qwen2.5-VL, the eight MRRE MathVista scores agree across Tables 1 and 14 (p. 13) and average 57.70, against 57.1 in Table 2. A positive average effect remains under the Table 1 calculation.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.acl.xml) · pp. 24810-24829 · CRC32 4690bab3

---

[ACL Anthology PDF](https://aclanthology.org/2026.acl-long.1138.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `ccc5f02bb7409e9cbb8b5d2db8a515a932051fc32cf1914edcb8713a303d022b`
