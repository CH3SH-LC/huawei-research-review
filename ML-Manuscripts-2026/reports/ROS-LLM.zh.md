[返回目录](../README.md) · [English](ROS-LLM.en.md) · 二级

# 式（5）选择较小的回报，算法 1 却保留回报较大的候选

**ROS-LLM: A Framework for Embodied AI**

Christopher E. Mower, Yuhui Wan, Hongzhan Yu, Antoine Grosnit, Jonas Gonzalez-Billandon, Matthieu Zimmer, Puze Liu, Daniel Palenicek, Davide Tateo, Jan Peters, Kaixian Qu, Mike Zhang, Guowei Lan, Andrei Cramariuc, Cesar Cadena, Marco Hutter, Guangjian Tian, Yuzhen Zhuang, Kun Shao, Xingyue Zhuang, Jianye Hao, Jun Wang, Haitham Bou-Ammar

[Nature Machine Intelligence 8(3), 2026 · Research Square v1 (2025)](https://doi.org/10.1038/s42256-026-01186-z) · [完整原件](../papers/ROS-LLM.pdf) · [原件来源](https://www.researchsquare.com/article/rs-6046846/latest.pdf) · [Python](../checks/ROS-LLM.py)

[Crossref](https://api.crossref.org/works/10.1038/s42256-026-01186-z) · [Research Square v1](https://doi.org/10.21203/rs.3.rs-6046846/v1)

## 署名与出处

第 3 页署名中，Christopher E. Mower、Hongzhan Yu 等标号 1 对应英国华为诺亚方舟实验室。证据为 Research Square 2025 年 4 月 24 日 v1。第 2 页另列 2026 年期刊版及其 DOI。本文仅核对旧稿，题名和作者按第 3 页抄录。

## 原文定位

PDF 第 19 页给出提高成功率的优化目标。第 28 页式（5）以折扣回报的期望定义 R，并取 arg min。第 29 页算法 1 第 2、5、7 至 9 行将当前最优值初始化为负无穷，并在新 R 较大时更新。

## 核算

考虑两轮分别搜索候选回报 {0.2,0.9} 与 {0.4,0.8}。若按第 5 行每轮先解式（5），得到 0.2 和 0.4，再按第 7 行保留 0.4。全部候选中最小为 0.2，最大为 0.9。两层选择并用，既没有最小化所有候选的 R，也没有最大化它。

## 影响与边界

内层最小、外层最大可以定义另一个问题，但稿件将算法表述为求解式（5），并未给出这样的双层目标。即使将 R 改读为成本，内外比较方向仍然不同。无法据此判定实际运行所用的方向或期刊版写法。

## 原页摘图

[p. 3](../papers/ROS-LLM.pdf#page=3)

![p. 3](../evidence/ROS-LLM-1-p3.png)

[p. 2](../papers/ROS-LLM.pdf#page=2)

![p. 2](../evidence/ROS-LLM-2-p2.png)

[p. 19](../papers/ROS-LLM.pdf#page=19)

![p. 19](../evidence/ROS-LLM-3-p19.png)

[p. 28](../papers/ROS-LLM.pdf#page=28)

![p. 28](../evidence/ROS-LLM-4-p28.png)

[p. 29](../papers/ROS-LLM.pdf#page=29)

![p. 29](../evidence/ROS-LLM-5-p29.png)

SHA-256 · `eab834c307898df7fa2cbf07413cb41b0fbe035613790f1de31bbb4cebcf4e73`
