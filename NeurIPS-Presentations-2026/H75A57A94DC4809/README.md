# 两行 SIRL 宏平均偏低，32B 对比的领先幅度随之改变

**PEARL: Solver-in-the-Loop Interactive Optimization Modeling from Natural Language**  
NeurIPS 2026 海报 · H75A57A94DC4809 · 第2级

[下载原件](original.png) · [会方来源](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152032.png) · [check.py](check.py)

海报页首 Yuan Lan、Fan Zhang 标 3，单位 3 为 Huawei Technologies Co., Ltd.。

## 逐项核对

右上 Experiments & findings 主表，从 NL4Opt 到 Resocratic 共八列。只取 ± 之前的点估计，不使用 Micro Avg。

按八项等权计算，SIRL-Qwen2.5-7B 为 355.92 ÷ 8 = 44.49，海报列 36.81。32B 为 548.20 ÷ 8 = 68.525，海报列 60.07。其余 12 行的均值都与所列宏平均相差不到 0.01。PEARL 的 69.71 可还原，按分项计算，它对 32B 的领先幅度从表中 9.64 分缩至 1.185 分。

改用一套共同的非负列权重也无法还原。对每一行，把每格减去该行的 Macro Avg，单位取 0.01。若存在共同权重且权重和为 1，分项和均值各允许半单位舍入后，每行加权差至多为 1 个单位。

- 取 3 倍 SIRL 7B 的差，减 2 倍 Qwen3-235B-A22B-Think-2507 和 3 倍 OptMATH-Qwen2.5-32B 的差。八列最小值为 448，加权差却至多为 8。
- 取 5 倍 SIRL 32B 的差，减 2 倍 DeepSeek-V3.2-Think-685B 和 4 倍 PEARL 的差。八列最小值为 1,237，上限只有 11。

两处均不能靠统一调整权重解释。分项本身有误或不同方法使用不同统计范围仍有可能。这里只比较海报的点估计，不重算不确定性，不判断显著性，亦不将同题稿件当作独立实验。

## 原件局部

**作者与单位** · 左上角起算的像素坐标 (1699, 298, 4020, 468)

![作者与单位](view-1.png)

**主表中八项成绩及宏平均** · 左上角起算的像素坐标 (1690, 656, 4400, 1336)

![主表中八项成绩及宏平均](view-2.png)

## 复核方法

脚本核对原件指纹，并用 Pillow 逐像素核对局部图。脚本中的表值或编号由人工抄录，解读计算前请与局部图逐项比对。

```sh
python check.py
```

下载原件 SHA-256 `40a92e0ef4f7a74af508f08d8717110bf9beae16ade1d9804599d35f3dafd66b`
