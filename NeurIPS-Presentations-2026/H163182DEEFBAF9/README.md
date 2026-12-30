# WorldCoder-Core 环图的 15 项占比合计为 92.3%

**WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis**  
NeurIPS 2026 海报 · H163182DEEFBAF9 · 第2级

[下载原件](original.png) · [会方来源](https://neurips.cc/media/PosterPDFs/NeurIPS%202026/139687.png) · [check.py](check.py)

页首 Yubin Wang、Haitao Yang、Yuxiang Zhang、Bin Wang 均标 3，对应华为诺亚方舟实验室。

## 逐项核对

左下角环图中心标注 WorldCoder-Core，N = 205。图例把 15 个领域分为 Application、Simulation 和 Rendering 三组。左侧 Dev、Robust、Extended 的数字是其他集合的题数。

三组各五个标签。应用组为 8.9、8.4、8.4、6.9、5.9，合计 38.5%。模拟组为 12.7、6.8、5.4、4.4、1.5，合计 30.8%。渲染组为 6.3、5.9、5.9、4.4、0.5，合计 23.0%。三组合计 92.3%，比完整环图少 7.7 个百分点。

每项保留一位小数，即使 15 项全部向下舍入半个末位，也只能相差 0.75 个百分点。若分母是 205 个等权任务，应用组的前四项都无法对应整数题数，第五项 5.9% 则可由 12 题得到。例如 18/205 约为 8.78%，19/205 约为 9.27%，都不能舍入为 game 的 8.9%。

图例没有列出剩余类别。这里确认的是图示占比不闭合。题数检验以任务等权为条件，不据此推断遗漏了多少道题，也不改变海报上的评测结果。

## 原件局部

**作者与单位** · 左上角起算的像素坐标 (1280, 270, 3910, 588)

![作者与单位](view-1.png)

**核心集环图与三组标签** · 左上角起算的像素坐标 (1080, 2300, 1815, 2775)

![核心集环图与三组标签](view-2.png)

## 复核方法

脚本核对原件指纹，并用 Pillow 逐像素核对局部图。脚本中的表值或编号由人工抄录，解读计算前请与局部图逐项比对。

```sh
python check.py
```

下载原件 SHA-256 `9741ddfd59b9dacb4eaee08916c212d6f5a0333ce7c01ed392996a57fc097ffe`
