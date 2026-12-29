# RoboHarness · π₀ 行的均值 / The π₀ average

**二级，限 v1 和 v2 的表 1。** / **Tier II, confined to Table 1 in v1 and v2.**

[版本表](README.md) · [Revision history](index.en.md) · [v1, p. 7](papers/2607.18060v1.pdf#page=7) · [v2, p. 7](papers/2607.18060v2.pdf#page=7) · [v3, p. 6](../../arXiv-2026/papers/R260718060.pdf#page=6) · [v3 报告 / Report](../../arXiv-2026/reports/R260718060.md) · [计算 / Code](verify_versions.py)

## 为什么旧稿的平均数不可能成立

v1、v2 第 1 页都列有 Huawei Noah’s Ark Lab。第 7 页表 1 的 π₀ 行，七个扰动类别的成功率依次为 61.0%、63.5%、76.4%、79.0%、80.1%、61.0% 和 85.0%。末列 Average 列出 53.6%。两版的该行相同。

用任何非负权重给这七项求平均，只要权重和为 1，结果就不会小于最小值。给每格保留一位小数的舍入余量，最小分项至少为 60.95%，末列至多为 53.65%。两者仍相隔至少 7.30 个百分点。即使把 Original 列的 94.2% 也纳入，结论仍成立。此处无法确定哪一格需要修改，也未取得逐次原始测量。

**v3 已改。** 第 6 页表 1 的 π₀ 行分项改为 40.8、63.5、76.4、84.1、80.1、61.0、89.3。沿用[主报告](../../arXiv-2026/reports/R260718060.md)核过的七组官方题数，按 1,550、1,537、1,525、1,076、1,601、1,599、1,142 加权，得到 69.3520%，与新表 69.4% 一致。旧稿的 π₀ 问题不适用于 v3。各版作者说明及会务状态以各自记录为准。

## Why the earlier average is infeasible

Both v1 and v2 list Huawei Noah’s Ark Lab on page 1. Table 1 on page 7 gives seven success rates for π₀, in order, of 61.0%, 63.5%, 76.4%, 79.0%, 80.1%, 61.0% and 85.0%. Both versions print 53.6% under Average.

A weighted mean with nonnegative weights summing to one cannot fall below the smallest component. Allowing for rounding to one decimal place, every component is at least 60.95% and the printed average is at most 53.65%. The gap is at least 7.30 percentage points. Including the Original value of 94.2% would preserve the contradiction. The table alone cannot identify which entry to change. Individual measurements were unavailable.

**Version 3 revises this row.** Table 1 on page 6 gives 40.8, 63.5, 76.4, 84.1, 80.1, 61.0 and 89.3. Applying the official counts checked in the [main report](../../arXiv-2026/reports/R260718060.md), in order 1,550, 1,537, 1,525, 1,076, 1,601, 1,599 and 1,142, gives 69.3520%. This rounds to the 69.4% in v3. The earlier π₀ finding does not apply to v3. Conference status remains version-specific.

## 原表对照 / Original table excerpts

![v1 · p. 7](table-v1.png)

![v2 · p. 7](table-v2.png)

![v3 · p. 6](table-v3.png)
