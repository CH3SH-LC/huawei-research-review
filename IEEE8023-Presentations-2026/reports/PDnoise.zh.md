# 第 3 页完整信噪比公式把瓦特平方与安培平方相加

[目录](../README.md) · [English](PDnoise.en.md) · [Python](../checks/PDnoise.py) · [议程摘录](../evidence/PDnoise/agenda.json)

**Proposed Baseline for 400GPL 500m objectives**  
Xiaojie Fan, Ping Liao, Yu Xu · Huawei Technologies  
P802.3dv · November 2026 plenary · 10 Nov 2026 (index) · II

右下表把光电探测器噪声 σ_PD 的单位写成 W。完整接收信噪比公式在分母直接加上 σ_PD²，量纲为 W²。前两项和分子均为 A²，不能按表中单位这样相加。

## 核对

表中响应度 R 为 A/W，接收光功率 P_s 和发射端噪声 σ_tx,n 均为 W。于是 (R P_s)² 和 (R σ_tx,n)² 均为 A²。输入噪声谱密度 IRN 为 A/√Hz，带宽 BW 为 Hz，故 (IRN √BW)² 也为 A²。若 σ_PD 表示等效电流噪声，单位应为 A。若沿用 W，则须说明并写出到电流的换算。脚本按图中公式手工转录量纲，检查三个基本单位的指数。

## 范围

同页简化式略去光电探测器和发射端噪声。按第 4 页各行倍数计算 20 log₁₀(IRN 倍数 × √BW 倍数 ÷ R 倍数)，可复得 2.5、3.5、3.0、9.0 dB。冲突限于完整式与变量表，不能据此否定后续预算。

## 版本与来源

**fan_x_3dv_01a_2611.pdf **

[PDF](../papers/PDnoise.pdf) · [p. 1](../papers/PDnoise.pdf#page=1) · [p. 3](../papers/PDnoise.pdf#page=3) · [p. 4](../papers/PDnoise.pdf#page=4) · [IEEE 802.3](https://www.ieee802.org/3/dv/public/2611/index.html) · [IEEE PDF](https://www.ieee802.org/3/dv/public/2611/fan_x_3dv_01a_2611.pdf)

SHA-256 `12b2042afdb7246f38a264809411b842d49ac7826f7aaac2e5624b0dbc29866d`

## 原页

[PDnoise.pdf · p. 1](../papers/PDnoise.pdf#page=1)

![PDnoise.pdf · p. 1](../evidence/PDnoise/PDnoise-p1.png)

[PDnoise.pdf · p. 3](../papers/PDnoise.pdf#page=3)

![PDnoise.pdf · p. 3](../evidence/PDnoise/PDnoise-p3.png)

[PDnoise.pdf · p. 4](../papers/PDnoise.pdf#page=4)

![PDnoise.pdf · p. 4](../evidence/PDnoise/PDnoise-p4.png)
