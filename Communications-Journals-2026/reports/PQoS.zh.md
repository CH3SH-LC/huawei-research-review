[返回目录](../README.md) · [English](PQoS.en.md) · 二级

# 图 6 把噪声加在测试输入，文字写成训练输入

**6G-Enabled Cooperative Connected and Automated Mobility: Are We There Yet?**

Mate Boban, Alessandro Bazzi, Claudia Campolo, Alexey Vinel, Mario Castaneda, Luca de Nardis, Eirini Liotou, Jérôme Härri, Nikolaos Koursioumpas, Lina Magoula, Barbara Masini, Antonella Molinaro, Lei Wan, Tommaso Zugno

[IEEE OJ-ITS 7 (2026)](https://doi.org/10.1109/ojits.2026.3749067) · [完整原件](../papers/PQoS.pdf) · [原件来源](https://publikationen.bibliothek.kit.edu/1000199263/196727130) · [Python](../checks/PQoS.py)

## 署名与出处

首页标号 1 将 Mate Boban、Mario Castaneda 和 Tommaso Zugno 列在华为技术杜塞尔多夫公司慕尼黑研究中心。采用卡尔斯鲁厄理工学院存档的 IEEE 版本。

## 原文定位

PDF 第 17 页图 6 横轴标注在测试时给 SINR 引入噪声。该页右栏末尾至第 18 页左栏开头讨论的却是训练输入噪声，并给出低于 3 dB 时误差低于 2% 的结论。

## 核算

两种设置对应不同的问题。即便把文字改读为测试阶段，图中的蓝线也在 3 dB 之前越过 2% 线。图像宽 642、高 482 像素，坐标从左上角的零开始。横轴 0 和 10 对应约第 92、601 列。第 232 列约为 2.75 dB，曲线在第 241 行附近。以 0.4 和 1.2 Mbps 两条参考线的第 388.5 和 127.5 行作线性标定，读出约 0.85 Mbps，高于 40 Mbps 的 2% 即 0.8 Mbps。相同方法估计零噪声处的误差约 0.35 Mbps，正文写 0.38 Mbps。

## 影响与边界

图像读数属于估算，零噪声处两种数值都低于 1%。图 6 不能直接说明在训练阶段注入噪声会产生什么效果。这里只核查图文对应关系和曲线所示的阈值，不评价模型本身。

## 原页摘图

[p. 1](../papers/PQoS.pdf#page=1)

![p. 1](../evidence/PQoS-1-p1.png)

[p. 17](../papers/PQoS.pdf#page=17)

![p. 17](../evidence/PQoS-2-p17.png)

[p. 17](../papers/PQoS.pdf#page=17)

![p. 17](../evidence/PQoS-3-p17.png)

[p. 18](../papers/PQoS.pdf#page=18)

![p. 18](../evidence/PQoS-4-p18.png)

SHA-256 · `0cd1f09d84ca91b9c520fd2b5773ac34e9139f654bcc82e49d9fa983a8b68f89`
