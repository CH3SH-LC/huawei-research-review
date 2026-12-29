[中文索引](../README.md) · [English index](../index.en.md) · [中文](#zh) · [English](#en) · [核验 / Verify](#verify)

# High-Dimensional Analysis of Bootstrap Ensemble Classifiers

AISTATS 2026 · tiomoko26a · [PMLR 300, pp. 712-720](https://proceedings.mlr.press/v300/tiomoko26a.html) · [完整定稿 / Full paper](../papers/tiomoko26a.pdf) · [来源 PDF / Source PDF](https://raw.githubusercontent.com/mlresearch/v300/main/assets/tiomoko26a/tiomoko26a.pdf) · [OpenReview](https://openreview.net/forum?id=HRNBXXmTwh)

**首页署名 / Affiliation, p. 1**　Malik Tiomoko → Huawei Noah’s Ark Lab, France

**PDF 页序 / PDF pages**　[p. 1](../papers/tiomoko26a.pdf#page=1) · [p. 3](../papers/tiomoko26a.pdf#page=3) · [p. 4](../papers/tiomoko26a.pdf#page=4) · [p. 5](../papers/tiomoko26a.pdf#page=5) · [p. 7](../papers/tiomoko26a.pdf#page=7) · [p. 14](../papers/tiomoko26a.pdf#page=14) · [p. 15](../papers/tiomoko26a.pdf#page=15)

<a id="zh"></a>

## 定理 4.1 的条件允许均匀分布极限，分类误差公式也反向计数

**一级 · 主要理论命题或其证明需要限定**

第 5 页定理 4.1 仅要求第 4 页假设 3.1、3.2，即同比例增长、样本独立和指数集中等。以下例子也符合第 14 页更窄的增长比例以及整矩阵集中条件。取 n = 2d，训练标签固定，−1 和 +1 各 d 个。每个样本独立取 Z 在 [1,2] 上均匀分布，置 x = yZ e₁，e₁ 为第一坐标单位向量。类均值为 ±(3/2)e₁，两类协方差均为 e₁e₁ᵀ/12。假设未规定满秩。将 Z 写为 1+Φ(G)，其中 G 为标准正态变量，Φ 为其分布函数。由于 Φ 的导数至多为 1/√(2π)，从独立标准正态数组到整矩阵 X 的映射在欧氏范数和 Frobenius 范数下有同样的利普希茨上界。第 14 页末说明了标准高斯的集中性及其在利普希茨变换下的保持性。单列和整矩阵因而都满足所需集中条件。

按第 3 页取两个各含 d 个样本的重采样子集，正则系数均为 1。每个子集的权重向量只有第一坐标可能非零，值为 Z 的样本均值除以 1 加 Z² 的样本均值。原样本两项均值依大数定律趋于 3/2、7/3。给定原样本，均匀有放回抽样的两项均值条件方差均为 O(1/d)，故两个子集的系数都趋于 9/20。对独立正类测试点，平均分数因此依分布趋于 [9/20,9/10] 上的均匀分布。其方差 27/1600 大于零，支撑有界，排除了退化与非退化高斯极限。第 15 页 §10.2 另提零均值和单位协方差，不能把这两条后加条件当成定理前提。该反例限定主定理的适用范围，不否定专门的高斯数据分析。

### 正确率和误差率

第 4 页将正分数判为第 2 类。在阈值为 0、等先验、类均值 −1 与 1、标准差均为 1 的高斯例子中，错误率是第 1 类的右尾与第 2 类的左尾加权之和，约为 0.1587。第 5 页备注 4.1 却取相反两尾，得 0.8413，即正确率。即使纠正两尾，最佳阈值也未必在两个均值之间。将先验改成 0.9 和 0.1，令加权密度相等可得最优阈值 ln(9)/2 ≈ 1.099，大于 1。

第 14 页称正确率为预测正确的比例，公式中指示函数却统计预测与真值不等。第 7 页链接的作者代码 [theory.py 第 18–29 行](https://github.com/hcherkaoui/optimal_bootstrap/blob/33fac5ad39a6f962004808087dc9a09dc036c26a/optm/theory.py#L18-L29)将不等记为错误、相等记为正确。[第 108–115 行](https://github.com/hcherkaoui/optimal_bootstrap/blob/33fac5ad39a6f962004808087dc9a09dc036c26a/optm/theory.py#L108-L115)对较大均值取左尾，对较小均值取右尾，在上述等先验例子中与正确的误差方向相符。静态对读不能确定论文出图所用版本。

<a id="en"></a>

## Theorem 4.1 permits a uniform limit, and the error formula counts correct predictions

**Tier 1 · Main theoretical claim or proof requires qualification**

Theorem 4.1 on p. 5 invokes Assumptions 3.1 and 3.2 on p. 4. This example also satisfies the narrower aspect ratio and whole-matrix concentration on p. 14. Let n = 2d and fix d training labels of each sign. Draw an independent Z uniformly on [1,2] for each example and set x = yZ e₁, where e₁ is the first coordinate vector. The means are ±(3/2)e₁ and both covariance matrices are e₁e₁ᵀ/12. Full rank is not required. Write Z = 1+Φ(G) with G standard normal and Φ its CDF. Its derivative is at most 1/√(2π), so the map from independent standard normal inputs to X has the same Lipschitz bound from Euclidean to Frobenius norm. Gaussian concentration and its preservation by Lipschitz maps, recalled at the bottom of p. 14, apply to both the columns and the entire matrix.

Take two bootstrap replicates of size d with penalty 1 in the p. 3 formula. Only the first weight can be nonzero. It equals the sample mean of Z divided by one plus the sample mean of Z². In the original sample the two empirical moments converge to 3/2 and 7/3 by the law of large numbers. Conditional on the data, uniform resampling with replacement gives both empirical moments conditional variance O(1/d). Each replicate coefficient thus converges to 9/20. On an independent positive test point the averaged score converges in distribution to the uniform law on [9/20,9/10]. Its variance is 27/1600 and its support is bounded. Neither a degenerate nor a nondegenerate Gaussian has these properties. Section 10.2 on p. 15 mentions zero mean and identity covariance, which are absent from the theorem’s hypotheses. This limits the main theorem’s scope and leaves the special Gaussian analysis open.

### Accuracy and error

Page 4 assigns positive scores to class 2. Take threshold 0, equal priors, Gaussian means −1 and 1, and both standard deviations 1. Errors combine the upper tail of class 1 and lower tail of class 2, giving about 0.1587. Remark 4.1 on p. 5 takes the opposite tails and gives 0.8413, the accuracy. Even after correcting the tails, the optimum need not lie between the means. With priors 0.9 and 0.1, equating the weighted densities gives the minimizing threshold ln(9)/2 ≈ 1.099, above 1.

Page 14 describes accuracy as the proportion of correct predictions, yet its indicator counts unequal predictions and labels. In the code linked on p. 7, [theory.py lines 18–29](https://github.com/hcherkaoui/optimal_bootstrap/blob/33fac5ad39a6f962004808087dc9a09dc036c26a/optm/theory.py#L18-L29) treat inequality as error and equality as accuracy. [Lines 108–115](https://github.com/hcherkaoui/optimal_bootstrap/blob/33fac5ad39a6f962004808087dc9a09dc036c26a/optm/theory.py#L108-L115) use the lower tail at the higher mean and the upper tail at the lower mean. This agrees with the error calculation in the equal-prior example. Static inspection does not establish which revision produced the figures.

<a id="verify"></a>

## 核验 / Verification

复算见 [checks.py](../checks.py) 的 `case_tiomoko26a`，从专题目录运行下方命令。数字核验只覆盖列出的计算，证明和解释需对读原文。

See `case_tiomoko26a` in [checks.py](../checks.py). Run from the AISTATS directory. The calculation checks the stated quantities. Read the proof or interpretation alongside the paper.

```sh
python verify.py tiomoko26a
```

[方法和限制 / Methods and limits](../VERIFY.md) · [来源 / Sources](../sources.csv)

SHA-256 · `d9f0ae4fd24eeeaa919d0f10febdaa084899088f12c8400ca2c4a4853976b222`
