[返回目录](../README.md) · [English](ALOD.en.md) · 二级

# 将每行的分组数当成了采样总数

**Real-Time Rendering Methods With Adaptive Levels of Detail for Fast Rendering of Parametric Objects on Modern GPUs**

Johannes Unterguggenberger, Lukas Lipp, Michael Wimmer, Markus Steinberger, Bernhard Kerbl, Markus Schütz

[IEEE TVCG 32(7), 4931–4944 (2026)](https://doi.org/10.1109/tvcg.2025.3638697) · [完整原件](../papers/ALOD.pdf) · [原件来源](https://www.cg.tuwien.ac.at/research/publications/2026/UNTERGUGGENBERGER-2026-ALOD/UNTERGUGGENBERGER-2026-ALOD-paper.pdf) · [Python](../checks/ALOD.py)

## 署名与出处

第 4931 页将 Johannes Unterguggenberger 和 Markus Steinberger 的单位列为包括 Huawei Technologies 在内的多家机构。维也纳工业大学托管的是 IEEE TVCG 第 32 卷第 7 期的连续页码版。2025 年 12 月 2 日首次发表，所核期次为 2026 年 7 月。

## 原文定位

第 4937 页（PDF 第 7 页）左栏，点渲染方法把沿 u 方向的采样数定义为大于阈值 tᵤ 的最小 N 的倍数，又把它写作 ⌈tᵤ/N⌉，称其为固定 v 时的采样总数。同段稍后把 ⌈tᵤ/31⌉ 称为列数。第 4935 页图 7 及第 4937 页右栏解释了每列中哪些采样会输出像素。

## 核算

沿用图 6 的阈值 tᵤ=256，取正文的 N=31。⌈256/31⌉ 等于 9。31×8=248，31×9=279，故大于 256 的最小 31 的倍数是 279。9 既小于阈值，也不是 31 的倍数。

按图 7 的分组读法，9 列每列有 32 个采样位置，其中 31 个子组写像素，最后一个仅提供相邻数据。即便只数可写像素的位置，也要按每列 31 个计算。若阈值恰好是 N 的倍数，还需区分“大于”和“大于或等于”。这里特意选了没有整除争议的值。

## 影响与边界

两种读法会给出不同的采样密度，直接影响按正文实现的结果。图示给出了解读线索。这一矛盾只涉及算法表述，未验证实际着色器代码或性能测试。

## 原页摘图

[p. 1](../papers/ALOD.pdf#page=1)

![p. 1](../evidence/ALOD-1-p1.png)

[p. 1](../papers/ALOD.pdf#page=1)

![p. 1](../evidence/ALOD-2-p1.png)

[p. 5](../papers/ALOD.pdf#page=5)

![p. 5](../evidence/ALOD-3-p5.png)

[p. 5](../papers/ALOD.pdf#page=5)

![p. 5](../evidence/ALOD-4-p5.png)

[p. 7](../papers/ALOD.pdf#page=7)

![p. 7](../evidence/ALOD-5-p7.png)

[p. 7](../papers/ALOD.pdf#page=7)

![p. 7](../evidence/ALOD-6-p7.png)

SHA-256 · `77b50e5c3c5ec4fca914651a0d119abedae33037ffa0413d5f3d8eded846a91f`
