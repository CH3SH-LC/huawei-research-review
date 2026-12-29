[返回目录](../README.md) · [English](CatLLM.en.md) · 三级

# 表 1 把 F1 最优归给 CatLLM，表 2 把一处下降标成上升

**Multi-Context Concatenation Across Requests for LLMs**

Ziyi Cao, Jingbin Zhang, Shuai Wang, Shaobo Li, Bingquan Liu, Heng Xie

[Axioms 15(5), 303 (2026)](https://doi.org/10.3390/axioms15050303) · [完整原件](../papers/CatLLM.pdf) · [原件来源](https://mdpi-res.com/d_attachment/axioms/axioms-15-00303/article_deploy/axioms-15-00303.pdf) · [Python](../checks/CatLLM.py)

## 署名与出处

第 1 页 Jingbin Zhang 与 Shuai Wang 的上标 2 对应华为北京研究所。核对的是 MDPI 资源库提供的 Axioms 期刊 PDF。

## 原文定位

第 11 页表 1 的表题声称 CatLLM 在此取得最佳 F1。表中另列了 ΔAvg./Δ#。第 10 页末段专门区分这两个指标。表 2 列出不同拼接次数下的得分和相对 NoCat 的变化。

## 核算

**逐列比较。** 表 1 中，Qwen 的 AllCat 对 CatLLM 在两个数据集上为 33.34 对 32.70 和 40.11 对 33.58。Llama 的对应结果为 21.48 对 18.30 和 24.12 对 21.69。四项都是 AllCat 的 F1 更高。CatLLM 领先的是最右列，分别为 1.08 对 0.76 和 0.78 对 0.66。第 10 页正文也认可原始表现和这项比值的差别。

**正负号。** 表 1 中 Qwen 在 HotpotQA 上的 NoCat 基准为 32.81。表 2 中上下文个数为 6 时写 32.58，右下标为 +0.23。实际变化为 32.58−32.81=−0.23。用另一列的 +3.15 交叉核对，两列变化的平均为 (3.15−0.23)/2=1.46，正好对应 Avg. 的标注。

## 影响与边界

两处分别影响表题对指标的描述和一次分数变化的符号。这里不质疑按 ΔAvg./Δ# 比较时的排序，也不需要重跑模型。

## 原页摘图

[p. 1](../papers/CatLLM.pdf#page=1)

![p. 1](../evidence/CatLLM-1-p1.png)

[p. 10](../papers/CatLLM.pdf#page=10)

![p. 10](../evidence/CatLLM-2-p10.png)

[p. 11](../papers/CatLLM.pdf#page=11)

![p. 11](../evidence/CatLLM-3-p11.png)

[p. 11](../papers/CatLLM.pdf#page=11)

![p. 11](../evidence/CatLLM-4-p11.png)

SHA-256 · `71e99fbc7cb2f7a85029fd426e59d1e030c311c64e51965739f8522b16715bee`
