[返回目录](../README.md) · [English](xu26a.en.md) · 二级

# 表 1 低报 GPT-Select 的准确率，Qwen2.5-3B 组的差距由 20.3 个百分点缩到约 5.9

**Teaching LLMs According to Their Aptitude: Adaptive Switching Between CoT and TIR for Mathematical Problem Solving**

Xin Xu, Yan Xu, Tianhao Chen, Yuchen Yan, Chengwu Liu, Zaoyu Chen, Yufei Wang, Yichun Yin, Yasheng Wang, Qun Liu, Lu Yin

[PMLR 328 (CPAL 2026), 1025–1048](https://proceedings.mlr.press/v328/xu26a.html) · [完整原件](../papers/xu26a.pdf) · [出版方原文](https://raw.githubusercontent.com/mlresearch/v328/main/assets/xu26a/xu26a.pdf) · [Python](../checks/xu26a.py)

[evaluate.py L85–87](https://github.com/XinXU-USTC/TATA/blob/67b32fd88aa07f3a476164c53ae575b55909486f/src/eval/evaluate.py#L85-L87) · [Source excerpt](../evaluation-excerpt.txt)

## 署名与出处

第 1 页 Yan Xu、Yufei Wang、Yichun Yin、Yasheng Wang、Lifeng Shang、Qun Liu 的上标 2 对应 Huawei Noah’s Ark Lab。本文核查 PMLR 第 328 卷收录的 CPAL 2026 正文。

## 原文定位

第 7 页表 1 的 Qwen2.5-3B 和 Qwen2.5Math-7B 两组 GPT-Select 行，第 21 页表 10 的 LLaMA-3-8B、CoT + TIR 的 Token 行。两张表的表注均说明 OOD AVG 取四项域外均值，AVG 取全部六项均值。

## 核算

Qwen2.5-3B 的 GPT-Select 域外四项为 86.2、79.0、38.9、17.3，平均 55.35，加上域内 81.4 和 53.6 后六项平均 59.4，表列却是 33.8 和 45.0。Qwen2.5Math-7B 同法得到 60.875 和 66.05，表列 60.7 和 65.9。表 10 的词元数则为 426.1 和 413.3，表列 421.1 和 410.0。各分项及其平均值显示到一位小数，舍入最多造成 0.1 的差距，六项偏差均超出此界。

## 影响与边界

Qwen2.5-3B 的 TATA 六项平均约 65.3。按表中分项核算，TATA 对 GPT-Select 的优势约 5.9 个百分点，排名不变。作者仓库 evaluate.py 第 85–87 行求单个数据集的分数列均值，该处不能验证论文跨数据集汇总。未据此认定应改哪项原始成绩。

## 原页摘图

[p. 1](../papers/xu26a.pdf#page=1)

![p. 1](../evidence/xu26a-1-p1.png)

[p. 7](../papers/xu26a.pdf#page=7)

![p. 7](../evidence/xu26a-2-p7.png)

[p. 21](../papers/xu26a.pdf#page=21)

![p. 21](../evidence/xu26a-3-p21.png)

SHA-256 · `eff094cfe082553fcce083a6c89ea6323628b0d116b6fac324d3815bc29e13fd`
