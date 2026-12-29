[中文目录](../README.md) · [English index](../index.en.md) · [EMNLP 2026 · Main](https://aclanthology.org/2026.emnlp-main.1627/)

# DEEPCHART: How Far are LLMs from Faithful Data-Science Chart Generation?

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nemnlp-main.1627.pdf#page=1)　Kuicai Dong² · Huawei Technologies Co., Ltd.

[完整原文 / Full PDF](../originals/Nemnlp-main.1627.pdf)　[p. 5](../originals/Nemnlp-main.1627.pdf#page=5) · [p. 6](../originals/Nemnlp-main.1627.pdf#page=6) · [p. 7](../originals/Nemnlp-main.1627.pdf#page=7) · [p. 12](../originals/Nemnlp-main.1627.pdf#page=12) · [p. 13](../originals/Nemnlp-main.1627.pdf#page=13) · [p. 14](../originals/Nemnlp-main.1627.pdf#page=14)

[复算代码 / Recalculate](../checks/Nemnlp-main.1627.py) · [核验方法 / Verification](../VERIFY.md)

## 金融任务的执行率与列明的 290 条样本无法同时还原

第 5 页把 ER 定义为成功生成有效图表的测试实例比例。第 14 页 B.2 按执行日志判定每个输出是否成功。第 12 页表 7 给 Finance-Normal 和 Finance-Long 各列出 290 条。第 7 页所述的 50 条抽样限于 Ultra-Long，另见表 4。

按每例一次、分母 290 核对第 6 页表 2。GPT-5.2 的 Normal 执行率 0.8415 对应 244.035 次成功，四位小数的舍入误差最多为 0.0145 次，无法还原整数。16 个金融执行率中只有 0.5000 能按该分母还原。作为对照，学术任务的 16 个值均能按表 7 的 178 条还原。

分别在 1 到 290 中寻找能解释同一设置全部八个值的共同分母，两组都只有 284 符合。这只说明表格与何种计数相容，不能据此认定实际剔除了六条。若另有筛选、重复运行或分组平均，需要给出各组有效分母和汇总规则。此处不据此改写其他指标或模型排序。

## Finance execution rates do not reconcile with the listed 290 instances

Page 5 defines ER as the fraction of test instances yielding a valid chart. Appendix B.2 on p. 14 specifies a binary decision from execution logs. Table 7 (p. 12) lists 290 instances each for Finance-Normal and Finance-Long. The 50-instance sample on p. 7 concerns only Ultra-Long in Table 4.

Under one outcome per instance, multiply each ER in Table 2 (p. 6) by 290. GPT-5.2 scores 0.8415 on Normal, implying 244.035 successes. Rounding to four decimals allows at most 0.0145 of a success. Only 0.5000 of the 16 Finance rates fits this denominator. All 16 Academic rates fit the listed 178 instances.

Searching denominators 1 through 290 separately for each set of eight Finance rates leaves only 284 in both cases. This arithmetic does not establish that six records were removed. Filtering, repeated runs or group averages would require a description of the effective counts and aggregation. No other metric or ranking is revised here.

[原文局部 / PDF p. 6](../originals/Nemnlp-main.1627.pdf#page=6)

![PDF p. 6](../figures/Nemnlp-main.1627-1.png)

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.emnlp.xml) · pp. 37005-37031 · CRC32 31efd450

---

[ACL Anthology PDF](https://aclanthology.org/2026.emnlp-main.1627.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `708f13e153fee91f172712ad00b5e1e027ad03f3e7de737167164288e5336f33`
