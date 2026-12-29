[返回目录](../README.md) · [English](SpaFID.en.md) · 二级

# DP3 的成功率从 40% 降至 20%，正文将相对降幅写成 50 个百分点

**SpaFID: Predictive Inverse Dynamics for 3D-Aware Robotic Manipulation with Spatial Foresight**

Cui Miao, Zhisheng Lv, Jingyuan Sun, Yongfu Zha, Jie Peng, Xiaodong Wang

[Machines 14(12), 1395 (2026)](https://doi.org/10.3390/machines14121395) · [完整原件](../papers/SpaFID.pdf) · [原件来源](https://mdpi-res.com/d_attachment/machines/machines-14-01395/article_deploy/machines-14-01395.pdf) · [Python](../checks/SpaFID.py)

## 署名与出处

第 1 页作者 Jingyuan Sun 标注单位 2，即 Huawei Technologies, Beijing。核查件为 MDPI 资源库中的 Machines 期刊 PDF。

## 原文定位

第 18 页首段把更换物体时的成功率降幅并列为 SpaFID 11、Lift3D 18、DP3 50 个百分点。图 8 左图 DP3 标注 −50%。同页表 11 说明括号为百分点变化，并给出每个方法原条件和更换物体后的成功率。

## 核算

按表 11 的 Original 和 Object 两行，DP3 从 40% 降到 20%，相差 20 个百分点。只有以原成功率为分母计算 (40−20)/40，才得到相对下降 50%。Lift3D 从 90% 降至 72%，下降 18 个百分点，相对下降 20%。SpaFID 从 100% 降至 89%，下降 11 个百分点，相对下降 11%。

图 8 对 DP3 写 −50%，与相对变化相符，对 Lift3D 则写 −18%，数值对应百分点差。正文把两种算法得到的数值当成同一单位。表 11 中三项括号标注分别是 −20、−18、−11，均能从成功率复算出来。

## 影响与边界

按同一百分点口径，DP3 与 SpaFID 的降幅之差为 9 个百分点，正文数字会使人算出 39 个百分点。这改变了差距大小，三种方法按降幅排列的顺序不变。核查限于这组干扰条件。

## 原页摘图

[p. 1](../papers/SpaFID.pdf#page=1)

![p. 1](../evidence/SpaFID-1-p1.png)

[p. 18](../papers/SpaFID.pdf#page=18)

![p. 18](../evidence/SpaFID-2-p18.png)

SHA-256 · `df840a4c3e35aba046de398a32d399a3943e2d367cae913d2257b59a8820b53e`
