[返回目录](../README.md) · [English](GUIGroup.en.md) · 二级

# 四种消融版本中三种低于最强基线，完整模型的 F1 仍然最高

**GUIGroup: Enabling Functional Layout Grouping With Multimodal Large Language Models**

Yulei Zhang, Yifan Yang, Zejun Zhang, Xiaoqian Li, Kui Liu, Zhenchang Xing, Xin Xia, Lingfeng Bao

[IEEE TSE 52(6), 1944–1959 (2026) · author copy](https://doi.org/10.1109/tse.2026.3688725) · [完整原件](../papers/GUIGroup.pdf) · [原件来源](https://baolingfeng.github.io/papers/TSE_GUIGroup.pdf) · [Python](../checks/GUIGroup.py)

[Crossref](https://api.crossref.org/works/10.1109/tse.2026.3688725)

## 署名与出处

首页列 Kui Liu 所属单位为华为。核查的是作者主页上带有 LaTeX 模板页眉的 PDF，不能据其页眉认定出版日期，也没有核实期刊版是否相同。

## 原文定位

对照第 1 页摘要、第 7 页表 I 的 Total、第 9 页表 II 以及第 10 页第 3 项结果解读。两表均使用 IoU 0.5 至 0.9 这一范围。

## 核算

表 I 八个基线中，GUI-G² 的 F1 为 0.4802，排在 CoT 的 0.4752 之前。完整方法的 0.5353 相比前者高 11.47%，相比后者高 12.65%。表 II 中 −f、−d、−fr 三个版本分别为 0.3577、0.3804、0.3474，只有 −r 的 0.5316 高于 0.4802。第 10 页却说所有版本都超过最强基线，并把 0.3046 作为比较值。这一数值对应表 I 的 Psychologically-Inspired。即使选它，0.3474 的相对提升也是 14.05%，与所写的 10.43% 不符。

## 影响与边界

这改变了对精简版本优势的判断。完整方法的总 F1 仍在表 I 中居首。只核对表中点估计，未根据离散度推断统计显著性。

## 原页摘图

[p. 1](../papers/GUIGroup.pdf#page=1)

![p. 1](../evidence/GUIGroup-1-p1.png)

[p. 1](../papers/GUIGroup.pdf#page=1)

![p. 1](../evidence/GUIGroup-2-p1.png)

[p. 7](../papers/GUIGroup.pdf#page=7)

![p. 7](../evidence/GUIGroup-3-p7.png)

[p. 9](../papers/GUIGroup.pdf#page=9)

![p. 9](../evidence/GUIGroup-4-p9.png)

[p. 10](../papers/GUIGroup.pdf#page=10)

![p. 10](../evidence/GUIGroup-5-p10.png)

SHA-256 · `9f8fcf14cf76360e5340410234d83e7a281bc73e7662c600d69dd680f2548d05`
