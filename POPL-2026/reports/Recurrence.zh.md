[返回目录](../README.md) · [English](Recurrence.en.md) · 二级

# 引理 6.7 的合并图检查可能遗漏两个旧事件之间新出现的违规

**Recurrence Sets for Proving Fair Non-termination under Axiomatic Memory Consistency Models**

Thomas Haas, Roland Meyer, Hernán Ponce de León, Andrés Lomelí Garduño

[Proc. ACM Program. Lang. 10(POPL), 45 (January 2026)](https://doi.org/10.1145/3776687) · [完整原件](../papers/Recurrence.pdf) · [原件来源](https://hernanponcedeleon.github.io/pdfs/popl2026.pdf) · [Python](../checks/Recurrence.py)

## 署名与出处

论文首页列 Hernán Ponce de León 和 Andrés Lomelí Garduño 所属单位为华为德累斯顿研究中心。采用作者网站上的 ACM 排版版，页码 45:1 至 45:35。

## 原文定位

第 4 至 5 页定义程序序 po 与 CAT 语法。第 15 页限定单调模型。第 18 页定义 6.4 至 6.5 合并过去的事件。第 19 页要求每个一致的具体历史接上新增事件后仍一致。第 20 页说明何时需要展开过去的写事件。第 21 页给出标记运算和引理 6.7，附录第 32 页证明中使用了派生边在合并后仍可推出的断言。

## 核算

令 A 表示有共同后继的两个栅栏事件，即 (po ∘ po⁻¹) ∩ (F × F)，其中 ∘ 按先左后右的顺序执行。令 B=A ∩ id，R=A ∖ B，要求 R 为空。R 恰好记录两个不同栅栏共享后继的情形。旧事件的身份不随执行延长而变，共同后继一旦出现就保留，故 A、B、R 和违规判断都单调。单线程先有栅栏 x、y，按第 19 页，旧历史只需检查未标记的 R。此时只有 x 有后继，R 为空。加上第三个栅栏 z 后，x 和 y 都在 z 之前，R 包含 (x,y) 与 (y,x)。对同一个旧历史，若先把 x、y 合为 ●，再追加 z，程序序只有 (●,●) 与 (●,z)。没有新增读操作，不触发展开。用 S={z} 标记后，A 与 A′ 都只有 (●,●)，B 与 B′ 也相同，所以 R′=(A′ ∖ B) ∪ (A ∖ B′) 为空。若 ● 不继承栅栏标记，这四个中间关系全空，检查同样通过。

## 影响与边界

因此合并图通过检查，至少一个一致的具体历史却在扩展后违规。问题在于执行延长时保持的“两个事件不同”，在多对一合并下不再保持。此处不指定需满足内存公平性的关系，不含普通读写操作，F × F 还排除了初始化写。本例只反驳引理中关于一致性的充分条件，不否定独立的递归集定理，也未检验工具对具体硬件模型的输出。

## 原页摘图

[p. 1](../papers/Recurrence.pdf#page=1)

![p. 1](../evidence/Recurrence-1-p1.png)

[p. 4](../papers/Recurrence.pdf#page=4)

![p. 4](../evidence/Recurrence-2-p4.png)

[p. 5](../papers/Recurrence.pdf#page=5)

![p. 5](../evidence/Recurrence-3-p5.png)

[p. 15](../papers/Recurrence.pdf#page=15)

![p. 15](../evidence/Recurrence-4-p15.png)

[p. 18](../papers/Recurrence.pdf#page=18)

![p. 18](../evidence/Recurrence-5-p18.png)

[p. 18](../papers/Recurrence.pdf#page=18)

![p. 18](../evidence/Recurrence-6-p18.png)

[p. 19](../papers/Recurrence.pdf#page=19)

![p. 19](../evidence/Recurrence-7-p19.png)

[p. 20](../papers/Recurrence.pdf#page=20)

![p. 20](../evidence/Recurrence-8-p20.png)

[p. 21](../papers/Recurrence.pdf#page=21)

![p. 21](../evidence/Recurrence-9-p21.png)

[p. 32](../papers/Recurrence.pdf#page=32)

![p. 32](../evidence/Recurrence-10-p32.png)

SHA-256 · `661c647bb02131646dd0f1172b3adbf6afd8bcfcd389a36c8d3f40bfddd823b7`
