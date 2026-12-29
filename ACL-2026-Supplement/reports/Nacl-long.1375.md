[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Main](https://aclanthology.org/2026.acl-long.1375/)

# MPR-GUI: Benchmarking and Enhancing Multilingual Perception and Reasoning in GUI Agents

**一级 · 主要结论或核心方法  /  Tier 1 · Main claim or central method**

[首页署名 / Author affiliation](../originals/Nacl-long.1375.pdf#page=1)　Yunfei Lu³ · Huawei Technologies Co., Ltd

[完整原文 / Full PDF](../originals/Nacl-long.1375.pdf)　[p. 1](../originals/Nacl-long.1375.pdf#page=1) · [p. 4](../originals/Nacl-long.1375.pdf#page=4) · [p. 5](../originals/Nacl-long.1375.pdf#page=5) · [p. 7](../originals/Nacl-long.1375.pdf#page=7) · [p. 8](../originals/Nacl-long.1375.pdf#page=8) · [p. 9](../originals/Nacl-long.1375.pdf#page=9) · [p. 23](../originals/Nacl-long.1375.pdf#page=23) · [p. 25](../originals/Nacl-long.1375.pdf#page=25)

[复算代码 / Recalculate](../checks/Nacl-long.1375.py) · [核验方法 / Verification](../VERIFY.md)

## 按论文权重，GUI-XLI 平均增益从 6.5 降至 4.17 个百分点，泰语由升转降

**条件**　按第 4 页 FPR-ACC 定义和第 23 页附录 A.7，前六项各权重 1，RI 为 1.5，SI 为 2，总权重 9.5。若第 7 页表 4 的八项分数就是计算输入，六组前后共 12 行中 10 行的合计差距超过 0.1 个百分点，超出分项和合计共同舍入所能解释的范围。

**直接影响**　Intern2.5VL-8B 的泰语基线由八项算得 58.52，与表中 58.5 一致。干预后 SI 从 52 降至 40，按权重合计为 56.73，表列 62.2。增益因此从 +3.7 改为 −1.79 个百分点。按表列六个增益等权平均为 6.45，与摘要及第 9 页结论的 6.5 相符。逐项复算后六组依次为 +7.98、−1.79、+4.62、+4.92、+5.27、+4.03，平均 +4.17。五组仍有提升，第 8 页关于泰语也改善的解读需要重核。

**交叉核对**　第 5 页表 2 同样有 8/42 行无法按定义还原。用原表总分可重现表 3 中 RI 与 FPR-ACC 的相关系数 0.7373，按分项重算为约 0.7779。第 9 页表 6 和第 25 页表 21 的加权总分则均在舍入范围内。表 6 中文 RI 从 84 到 80 另标为上升 0.3。

**标注核验**　第 23 页表 17 每项有六名评定者。按两类计票，一项得 r 票时 15 对中有 r(6−r) 对不同。由中文列得观察一致率 0.9029，表 18 列 0.9055。除英语外五列均有差异。若相应表格用了不同筛选、权重或输入版本，应分别列明。复算无法判定哪版数值才是实际实验输出。

## With the specified weights, the mean GUI-XLI gain falls from 6.5 to 4.17 points and the Thai result changes sign

**Condition.** Page 4 defines FPR-ACC as a weighted mean. Appendix A.7 on p. 23 assigns weight 1 to each of the first six dimensions, 1.5 to RI and 2 to SI, totaling 9.5. If the eight scores in Table 4 on p. 7 are the inputs, 10 of the 12 totals differ by more than 0.1 percentage point, beyond joint rounding of the inputs and output.

**Impact.** For Thai on Intern2.5VL-8B, the baseline is 58.52, consistent with 58.5. After intervention, SI falls from 52 to 40 and the weighted score is 56.73, compared with 62.2 printed. The gain changes from +3.7 to −1.79 points. The six reported gains average 6.45, consistent with 6.5 in the abstract and conclusion on p. 9. Recalculation gives +7.98, −1.79, +4.62, +4.92, +5.27 and +4.03, averaging +4.17. Five gains remain positive. The claim on p. 8 that Thai also improves needs clarification.

**Cross-check.** In Table 2 on p. 5, eight of 42 rows also fail. Its printed totals reproduce the Table 3 correlation of 0.7373 between RI and FPR-ACC. Recomputed totals give about 0.7779. Table 6 on p. 9 and Table 21 on p. 25 are compatible with the weights, although the Chinese RI change from 84 to 80 in Table 6 is marked as a gain of 0.3.

**Annotation check.** Table 17 on p. 23 gives six ratings per item. With binary votes, a split of r to 6−r has r(6−r) disagreeing pairs out of 15. The Chinese column yields observed agreement of 0.9029 versus 0.9055 in Table 18. Five columns differ, with English the exception. Alternative filters, weights or input versions would need separate documentation. These calculations cannot determine which values were actually obtained.

[原文局部 / PDF p. 7](../originals/Nacl-long.1375.pdf#page=7)

![PDF p. 7](../figures/Nacl-long.1375-1.png)

[原文局部 / PDF p. 23](../originals/Nacl-long.1375.pdf#page=23)

![PDF p. 23](../figures/Nacl-long.1375-2.png)

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.acl.xml) · pp. 29798-29832 · CRC32 55a7faa2

---

[ACL Anthology PDF](https://aclanthology.org/2026.acl-long.1375.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `9bfcc551c1d6fb61e6a56b2daad92cd4a0b10523c3394c4d0b0efcc21b846fce`
