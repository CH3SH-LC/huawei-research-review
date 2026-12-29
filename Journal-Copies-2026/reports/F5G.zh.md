[返回目录](../README.md) · [English](F5G.en.md) · 三级

# 图 6 的纵轴写每秒包数，图注写每分钟包数

**A Real-Time Energy-Efficient Monitoring and Management Framework for Sustainability of F5G-Advanced Networks**

Waleed Akbar, Francisco Javier Vilchez, Pablo Armingol Robles, Lluis Gifre, Ricard Vilalta, Óscar González de Dios, Juan Pedro Fernández-Palacios, Yi Lin, Liang Zhang, Raül Muñoz

[IEEE Communications Magazine 64(3), March 2026 · author copy](https://doi.org/10.1109/mcom.001.2500288) · [完整原件](../papers/F5G.pdf) · [原件来源](https://zenodo.org/records/18933750/files/A%20Real-Time%20Energy-Efficient%20Monitoring%20and%20Management%20Framework%20for%20Sustainability%20of%20F5G-Advanced%20Networks.pdf) · [Python](../checks/F5G.py)

## 署名与出处

Zenodo 稿件首页列 Yi Lin 和 Liang Zhang 所属单位为华为技术（巴黎）。期刊 DOI 用于查对题录，未确认期刊排版版是否沿用这个标注。

## 原文定位

PDF 第 6 页图 6(a)、(b) 的纵轴和图例写 Pkt/s，图注和下方左栏把该量写为每分钟的包数。横轴另有按一分钟取平均的说明。

## 核算

同一个流量数值若分别理解为每秒速率和每分钟计数，换算成统一单位后会差 60 倍。例如纵轴 0.95×10⁶ 若单位为包每秒，一分钟约有 5700 万个包。若指一分钟内有 95 万个包，则平均每秒只有约 1.58 万个包。

## 影响与边界

以一分钟为窗口计算每秒速率的平均值仍是包每秒。采样窗口可以解释“分钟”的来源，但没有消除文字与纵轴的单位差异。这里只标记图文标注，无法由此判定实际计数器的配置或节能量。

## 原页摘图

[p. 1](../papers/F5G.pdf#page=1)

![p. 1](../evidence/F5G-1-p1.png)

[p. 6](../papers/F5G.pdf#page=6)

![p. 6](../evidence/F5G-2-p6.png)

[p. 6](../papers/F5G.pdf#page=6)

![p. 6](../evidence/F5G-3-p6.png)

SHA-256 · `1af35ecdf7b3846755dda226a14c5d8d13ece316e846ff077b622bd5aff71047`
