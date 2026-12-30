# 表 2 的 Weight Avg 行无法按共同列权重得到 0.391

**S²MoE: Shared-Subspace Mixture of Sparse Experts for Model Merging**  
NeurIPS 2026 海报 · H6F5E2C9F786469 · 第2级

[下载原件](original.png) · [会方来源](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/152479.png) · [check.py](check.py)

页首 Hao Jiang、Guojie Zhu 标 4，单位 4 为 Huawei Technologies Ltd.。

## 逐项核对

右栏表 2，LLaMA-3.2-3B 的五类任务。Weight Avg 是方法名，行尾 AVG 才是待核的综合分。

五项为 0.378、0.242、0.192、0.431、0.398。相加得到 1.641，等权均值为 0.3282，比列出的 0.391 低 0.0628。其余六行与等权均值差至多 0.001。

即便允许不同列有不同权重，所有行共用同一套权重仍不成立。每格先减去本行 AVG，再以 0.001 为单位。若权重非负、总和为 1，分项和 AVG 各允许半单位舍入，每行加权差的绝对值至多为 1。逐列计算 4 倍 Task Arith. 的差减 4 倍 SMILE 的差再减 Weight Avg 的差，得到 33、169、35、48、21。最低也有 21，超过加权差上限 4+4+1=9。

按展示的五列等权重算，S²MoE 为 0.547，对 Weight Avg 的差从 0.155 变为 0.2188，次序不变。若分项录入有误或该方法独用另一套范围，仍需原始统计才能确定具体修正。这里不把其余行的舍入边界列为问题。

## 原件局部

**作者与单位** · 左上角起算的像素坐标 (122, 274, 3100, 451)

![作者与单位](view-1.png)

**表 2 的五项分数和 AVG** · 左上角起算的像素坐标 (2903, 1418, 4115, 1817)

![表 2 的五项分数和 AVG](view-2.png)

## 复核方法

脚本核对原件指纹，并用 Pillow 逐像素核对局部图。脚本中的表值或编号由人工抄录，解读计算前请与局部图逐项比对。

```sh
python check.py
```

下载原件 SHA-256 `607fbe8ae02209d2117f196c14314dc916c8d873cd363f0032ab31c9ee2d441b`
