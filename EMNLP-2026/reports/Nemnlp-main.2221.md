[中文目录](../README.md) · [English index](../index.en.md) · [EMNLP 2026 · Main](https://aclanthology.org/2026.emnlp-main.2221/)

# MemWM: Memory-Augmented Text-Based World Model

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nemnlp-main.2221.pdf#page=1)　Yujun Wang³ · Huawei Heisenberg Research Center

[完整原文 / Full PDF](../originals/Nemnlp-main.2221.pdf)　[p. 7](../originals/Nemnlp-main.2221.pdf#page=7) · [p. 8](../originals/Nemnlp-main.2221.pdf#page=8)

[复算代码 / Recalculate](../checks/Nemnlp-main.2221.py) · [核验方法 / Verification](../VERIFY.md)

## ALFWorld 的 All 列不能用统一的任务权重还原

第 8 页表 2 把六类任务成功率和 All 并列。按列取 Qwen2.5-7B 的 MemWM+Skill，减去两倍 Qwen3-8B 的 ITP，再加四倍 Qwen3-8B 的 WM。六类任务组合值最小为 180.10，All 的组合值却为 179.85。

若使用按同一批任务数加权的成功率，All 的组合必须介于六个分项组合的最小值和最大值之间。舍入最多解释 0.07 的差距。不同测试集或宏平均与逐题平均混用可能导致这一结果，需要列出各方法的样本和权重。该核对不影响表 1 的状态保真度指标。

## No common task weights recover the ALFWorld All column

Table 2 on p. 8 gives success rates for six task types and All. In each column take Qwen2.5-7B MemWM+Skill minus twice Qwen3-8B ITP plus four times Qwen3-8B WM. The smallest combined task value is 180.10, yet All gives 179.85.

With shared task weights the aggregate combination must fall between the smallest and largest component combinations. Joint rounding allows at most 0.07. Different test sets or a mix of macro and item averages could explain this and would require per-method counts and weights. The check does not address state fidelity in Table 1.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.emnlp.xml) · pp. 50542-50564 · CRC32 e322f9a6

---

[ACL Anthology PDF](https://aclanthology.org/2026.emnlp-main.2221.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `ff18c972d3ace93374850da81e21d9320c2b7a476ee001b982bf205b3874e020`
