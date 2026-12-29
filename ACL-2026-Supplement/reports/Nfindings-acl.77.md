[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Findings](https://aclanthology.org/2026.findings-acl.77/)

# From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-acl.77.pdf#page=1)　Tianze Liu² · Huawei Noah’s Ark Lab

[完整原文 / Full PDF](../originals/Nfindings-acl.77.pdf)　[p. 5](../originals/Nfindings-acl.77.pdf#page=5) · [p. 6](../originals/Nfindings-acl.77.pdf#page=6) · [p. 16](../originals/Nfindings-acl.77.pdf#page=16)

[复算代码 / Recalculate](../checks/Nfindings-acl.77.py) · [核验方法 / Verification](../VERIFY.md)

## 若每题评测一次，ALFWorld 的 40 个结果中有 39 个与表 6 题数不符

第 5 页写明 ALFWorld 以成功与否计二元奖励。表 1 在第 6 页把 Seen、Unseen 对应到验证集和测试集。第 16 页表 6 为这两组列出 194 和 211 题。若按每题一次、等权计分，AdaPlan-H 用 Llama-3.1-8B 的 Seen 分数 0.5429 对应 105.3226 次成功，即使允许四位小数舍入也没有整数解。

逐格按显示精度复算，40 个分数只有 0.5000 可以还原。改用表 6 中 ScienceWorld 一行的 140、134，分别有 17/20 和 19/20 个可还原，包含 76/140 和 79/134 两个 Llama 结果。可能是表 6 行标签互换，但仍有四项不合。若测试使用多次运行、分组均值或筛选后的子集，需要另列分母。该检查不能确定实际用过哪个数据集。

## With one binary score per task, 39 of 40 ALFWorld results conflict with Table 6 split sizes

Page 5 defines binary success on ALFWorld. Table 1 (p. 6) maps Seen and Unseen to validation and test. Table 6 (p. 16) gives 194 and 211 tasks respectively. Under one equally weighted trial per task, AdaPlan-H with Llama-3.1-8B at 0.5429 on Seen would imply 105.3226 successes. Rounding to four decimals permits no integer count.

At the precision printed in each cell, only 0.5000 out of 40 scores fits. Using the 140 and 134 shown for ScienceWorld gives 17 of 20 and 19 of 20 matches, including 76/140 and 79/134 for the two Llama scores. Swapped row labels are possible but leave four discrepancies. Repeated trials, grouped averages or filtered splits would need their own denominators. This cannot identify the dataset actually used.

[原文局部 / PDF p. 16](../originals/Nfindings-acl.77.pdf#page=16)

![PDF p. 16](../figures/Nfindings-acl.77-1.png)

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 1554-1569 · CRC32 83ccacf5

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-acl.77.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `e74a68e8d5f25f0301a944d99ed8ea2d34b264a674616c063e11aea64f43ede2`
