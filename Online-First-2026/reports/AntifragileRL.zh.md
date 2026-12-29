[返回目录](../README.md) · [English](AntifragileRL.en.md) · 二级

# 供给扰动下的最终偏度在图 10 中为 0.54，结论却写成 0.46

**Antifragile perimeter control: Thriving on disruptions through reinforcement learning**

Linghang Sun, Michail A. Makridis, Alexander Genser, Cristian Axenie, Margherita Grossi, Anastasios Kouvelas

[Reliability Engineering & System Safety 277 (2027), 113194 · online 2026-07-27](https://doi.org/10.1016/j.ress.2026.113194) · [完整原件](../papers/AntifragileRL.pdf) · [原件来源](https://zenodo.org/records/24838197/files/1-s2.0-S0951832026010033-main.pdf) · [Python](../checks/AntifragileRL.py)

## 署名与出处

首页以标记 c 将 Margherita Grossi 列在华为慕尼黑研究中心智能云技术实验室。Zenodo 存档的 Elsevier 排版原件注明 2026 年 7 月 27 日在线发表，正式卷期为 2027 年。

## 原文定位

PDF 第 11 页右栏结果段、图 10(c) 以及第 16 页结论。这里核对的是供给扰动，图 11 另有不确定性条件。

## 核算

图 10(c) 蓝线终点和正文都给出 0.54。结论重列 MPC、MPC-MHE 与基线 RL 的三个数 1.04、0.92、0.96，与图中其余端点一致，唯独所提方法换为 0.46。相对基线 RL 的偏度差因此从 0.96−0.54=0.42 变为 0.96−0.46=0.50。

## 影响与边界

两种读数下，所提方法的最终偏度都是四者中最低。现有证据能确定文内有两个不一致的终值，无法据此选定原始试验结果。

## 原页摘图

[p. 1](../papers/AntifragileRL.pdf#page=1)

![p. 1](../evidence/AntifragileRL-1-p1.png)

[p. 1](../papers/AntifragileRL.pdf#page=1)

![p. 1](../evidence/AntifragileRL-2-p1.png)

[p. 11](../papers/AntifragileRL.pdf#page=11)

![p. 11](../evidence/AntifragileRL-3-p11.png)

[p. 11](../papers/AntifragileRL.pdf#page=11)

![p. 11](../evidence/AntifragileRL-4-p11.png)

[p. 16](../papers/AntifragileRL.pdf#page=16)

![p. 16](../evidence/AntifragileRL-5-p16.png)

SHA-256 · `a2f228d1b860592fe10dc13af557a04aab1a84f99cd725297eace450b346224e`
