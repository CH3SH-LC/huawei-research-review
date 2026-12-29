[返回目录](../README.md) · [English](GFA.en.md) · 三级

# 式 (7) 下的转置位置使矩阵乘法无法进行

**Learning Graphical Models Under Low-Rank Factor Analysis Structure**

Rui Zhou, Jiaxi Ying, Wenqiang Pu, Licheng Zhao, Wenjie Wang

[ICASSP 2026](https://doi.org/10.1109/icassp55912.2026.11463936) · [完整原件](../papers/GFA.pdf) · [原件来源](https://ruihkust.github.io/_pages/papers/conferences/ICASSP2026-FAS.pdf) · [Python](../checks/GFA.py)

## 署名与出处

第 1 页 Wenjie Wang 的双剑号对应 Theory Lab, Central Research Institute, 2012 Labs, Huawei Technologies Co., Ltd.。核查件为香港科技大学作者网页上的 IEEE Xplore 排版本，ICASSP 2026 出版页 401–405。

## 原文定位

第 2 页左栏规定 r<p，U 有 p 行 r 列，M̃ 有 p 行 p 列，UᵀU=Iᵣ。右栏把式 (6) 分解为 r 个式 (7)，在其下写 bᵢ=[U M̃ Uᵀ]ᵢᵢ。第 3 页算法 2 第 4 行使用这个标量更新。

## 核算

按左侧结合，U 的 r 列与 M̃ 的 p 行不匹配。按右侧结合，M̃ 的 p 列也与 Uᵀ 的 r 行不匹配。以第 3 页合成实验的 p=100、r=5 为例，两种顺序都无法计算。展开式 (6) 中的平方范数，交叉项为 −2 tr(Λ Uᵀ M̃ U)，对应的标量为 [Uᵀ M̃ U]ᵢᵢ，所得矩阵恰好是 5×5。

## 影响与边界

将转置移到左侧 U 就可以从式 (6) 得到维数正确的表达式。该处仅列为公式排印问题，不据此判定代码用错矩阵或实验结果有误。

## 原页摘图

[p. 1](../papers/GFA.pdf#page=1)

![p. 1](../evidence/GFA-1-p1.png)

[p. 1](../papers/GFA.pdf#page=1)

![p. 1](../evidence/GFA-2-p1.png)

[p. 2](../papers/GFA.pdf#page=2)

![p. 2](../evidence/GFA-3-p2.png)

[p. 2](../papers/GFA.pdf#page=2)

![p. 2](../evidence/GFA-4-p2.png)

[p. 3](../papers/GFA.pdf#page=3)

![p. 3](../evidence/GFA-5-p3.png)

[p. 3](../papers/GFA.pdf#page=3)

![p. 3](../evidence/GFA-6-p3.png)

SHA-256 · `05b9f1859a1f2c831b6a7a7e95942174724b46ff605ce36fe039f0000766d686`
