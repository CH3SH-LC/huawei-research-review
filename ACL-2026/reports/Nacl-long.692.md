[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Main](https://aclanthology.org/2026.acl-long.692/)

# MATCH: Modulating Attention via In-Context Retrieval for Long-Context Transformers

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nacl-long.692.pdf#page=1)　Linrui Ma♠ · Huawei Canada

[完整原文 / Full PDF](../originals/Nacl-long.692.pdf)　[p. 6](../originals/Nacl-long.692.pdf#page=6) · [p. 7](../originals/Nacl-long.692.pdf#page=7)

[复算代码 / Recalculate](../checks/Nacl-long.692.py) · [核验方法 / Verification](../VERIFY.md)

## 64K 单实例检索的两种 MATCH 配置都低于原模型

第 6 页末至第 7 页称各上下文设置均优于对应稀疏基线。表 3 的 Qwen3 在 64K 的单实例准确率为 90.0%，加入 MATCH 后 k=4 和 8 分别为 84.7% 和 77.3%。多实例从 24.4% 升至 29.0% 和 26.6%。

若两列等权，原模型为 57.20%，两种配置为 56.85% 和 51.95%。若另有汇总权重需说明。整体 Avg. 列中两种配置仍高于原模型，不能据此把优势推广到每个长度和任务。

## Both MATCH settings fall below the original 64K single-instance score

Pages 6–7 describe gains across all context settings over the corresponding sparse baselines. In Table 3 the Qwen3 single-instance score at 64K falls from 90.0% to 84.7% and 77.3% for MATCH at k=4 and 8. Multi-instance accuracy rises from 24.4% to 29.0% and 26.6%.

Equal weighting at this length gives 57.20% for Qwen3 and 56.85% and 51.95% for the variants. Other weighting would need specification. Both still lead in the overall Avg. column. That advantage does not extend to every length and task.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.acl.xml) · pp. 15165-15179 · CRC32 0a0abf0f

---

[ACL Anthology PDF](https://aclanthology.org/2026.acl-long.692.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `4aecc4eccca160d3e9539d89c7ada78ad82f80695072d9935690fb0825ad16be`
