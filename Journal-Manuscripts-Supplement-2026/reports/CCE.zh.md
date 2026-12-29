[返回目录](../README.md) · [English](CCE.en.md) · 一级

# 静态解释的近似系数可以小于 1，在线算法的线性竞争比也无法按定理 4 排除

**Best of both worlds: contextual feature explanation**

Shuai An, Yang Cao, Jia Li, Yidong Li

[The VLDB Journal 35, 48 (2026) · Peer reviewed version](https://doi.org/10.1007/s00778-026-00998-0) · [完整原件](../papers/CCE.pdf) · [原件来源](https://www.pure.ed.ac.uk/ws/files/693706711/AnEtalVLDBJournal2026BestofBothWorlds.pdf) · [Python](../checks/CCE.py)

[Springer Nature](https://link.springer.com/article/10.1007/s00778-026-00998-0)

## 署名与出处

爱丁堡大学馆藏封面标为 Peer reviewed version。PDF 第 2 页将 Jia Li 的单位列为 Edinburgh Research Center, Central Software Institute, Huawei, UK。出版商记录确认期刊卷号与文章号。下文只核此馆藏稿，页码含封面。

## 原文定位

第 4 页介绍解释长度保证。第 7 页定义 α 一致性，要求在至少 α 比例的样本上，选取特征与目标相同的样本也与目标同标签。第 9 页定义 p 倍保证并给出定理 2(1)，第 10 页引理 3(1) 将该保证用于 SRK。第 11 页给出在线问题、竞争比定义和定理 4。第 12 页算法 2 及第 13 页证明还涉及初始化参数。

## 核算

**静态情形。** 只需两个对象，特征分别为 (0,0) 和 (1,1)，标签分别是 0 和 1，目标为第一个对象。令 α=1。空键无法区分两者，任一个单特征都是有效的相对键，最短长度为 1。文中要求返回的键与任何其他有效键相比长度至多为其 ln(α|I|) 倍。这里系数为 ln 2≈0.693，即使返回最短键，与另一个单特征键比较也要求 1≤0.693…。没有算法能达到这一界。取任意 m≥2 个对象 (j,j)，0≤j<m，只有目标 j=0 的标签是 0，其余均为 1，令 α=2/m，同样成立。

**在线情形。** 定理 4 称即使 α=1 也不存在有 O(n) 竞争比的确定性算法，n 是特征个数。考虑固定的确定性预测函数。尚未出现与目标标签不同的对象时，返回空集。首次出现不同标签后，此后每轮都返回全部 n 个特征。两阶段都满足一致性，特征集合只增不减。原因是全部特征均相同的对象必有相同的预测，第 2 页也明示全特征选择有效。第一阶段键长为零。第二阶段不同标签的对象一直保留在上下文中，任何离线合法键长度至少为 1。因此每轮都有 |E|≤n·OPT，包括 OPT=0 的轮次。即使另要求键非空，始终返回全部特征也满足相应的 n 倍界。

原证明给出的 n 对 1 的比较与线性竞争比相容。若将大 O 改为小 o，则含义变为排除次线性竞争比，上面的算法并未反驳该说法。另有一处独立的定义问题。算法 2 下方和第 13 页证明要求 k 为满足 2⁻ᵏ<1/n 的最大整数。每个满足条件的 k 加一仍满足，故最大值不存在。

## 影响与边界

前两处分别涉及静态近似保证与在线下界。给近似系数加下限、限制参数范围或改写竞争比的阶，都需另作说明。这里没有否定其他形式的对数近似、随机算法的期望界或实测性能。未取得出版社排印全文，不能判断定版是否保留相同表述。

## 原页摘图

[p. 2](../papers/CCE.pdf#page=2)

![p. 2](../evidence/CCE-1-p2.png)

[p. 1](../papers/CCE.pdf#page=1)

![p. 1](../evidence/CCE-2-p1.png)

[p. 2](../papers/CCE.pdf#page=2)

![p. 2](../evidence/CCE-3-p2.png)

[p. 4](../papers/CCE.pdf#page=4)

![p. 4](../evidence/CCE-4-p4.png)

[p. 7](../papers/CCE.pdf#page=7)

![p. 7](../evidence/CCE-5-p7.png)

[p. 9](../papers/CCE.pdf#page=9)

![p. 9](../evidence/CCE-6-p9.png)

[p. 10](../papers/CCE.pdf#page=10)

![p. 10](../evidence/CCE-7-p10.png)

[p. 11](../papers/CCE.pdf#page=11)

![p. 11](../evidence/CCE-8-p11.png)

[p. 12](../papers/CCE.pdf#page=12)

![p. 12](../evidence/CCE-9-p12.png)

[p. 13](../papers/CCE.pdf#page=13)

![p. 13](../evidence/CCE-10-p13.png)

SHA-256 · `cc33b918b04c8f4cd35f551195605ed487366f72648711f3c035a5c44c8098b9`
