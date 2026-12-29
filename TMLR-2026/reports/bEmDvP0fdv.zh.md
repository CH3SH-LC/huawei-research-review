[返回目录](../README.md) · [English](bEmDvP0fdv.en.md) · 三级

# PPGT 去掉 SPE 后，四项合计为 218，表中写成 234

**Plain Transformers Can be Powerful Graph Learners**

Liheng Ma, Soumyasundar Pal, Yingxue Zhang, Philip Torr, Mark Coates

[TMLR](https://openreview.net/forum?id=bEmDvP0fdv) · [完整原件](../papers/bEmDvP0fdv.pdf) · [作者存档](https://arxiv.org/pdf/2504.12588v4) · [Python](../checks/bEmDvP0fdv.py)

## 署名与出处

第 1 页 Soumyasundar Pal 和 Yingxue Zhang 署名 Huawei Noah’s Ark Lab, Montreal。核查 arXiv 2504.12588v4，页眉标明 TMLR 2026 年 6 月。

## 原文定位

第 10 页表 1 的 BREC 测试，比较 PPGT w/o SPE 和 PPGT 两行。四组测试总数为 60、140、100、100。

## 核算

去掉 SPE 的一行列出 60、50、100、8，和为 218。总数列写作 234，而准确率 54.5% 乘以 400 也得到 218。下一行保留 SPE 时末项为 24，合计确为 234，对应 58.5%。

## 影响与边界

若分项与百分比无误，两行相差 16 例，即 4 个百分点。仅总数列与其他列冲突，无需据此更改准确率或推断实际测试记录。

## 原页摘图

[p. 1](../papers/bEmDvP0fdv.pdf#page=1)

![p. 1](../evidence/bEmDvP0fdv-p1.png)

[p. 10](../papers/bEmDvP0fdv.pdf#page=10)

![p. 10](../evidence/bEmDvP0fdv-p10.png)

SHA-256 · `38fa2458c93e63c695fc43c5ac51d441cfcfd4abab68efef849fc8e7d8759c6a`
