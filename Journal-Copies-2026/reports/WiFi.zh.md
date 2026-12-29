[返回目录](../README.md) · [English](WiFi.en.md) · 二级

# 两条中心视距链路的信干噪比一升一降

**3D Wi-Fi Signal Measurement in Realistic Digital Twin Testbed Environments Using Ray Tracing**

Mengyuan Wang, Haopeng Wang, Haiwei Dong, Abdulmotaleb El Saddik

[IEEE TIM (2026) · HAL v1](https://doi.org/10.1109/tim.2026.3660422) · [完整原件](../papers/WiFi.pdf) · [原件来源](https://hal.science/hal-05507601v1/document) · [Python](../checks/WiFi.py)

## 署名与出处

HAL 存档 hal-05507601v1 第 2 页将 Haiwei Dong 列在渥太华大学和华为加拿大。本报告按存档稿本核算。

## 原文定位

PDF 第 2 页摘要称视距条件下的信干噪比持续改善。第 9 页分别说明办公室中心 Tx 与走廊中心 Tx2 的视距分量。第 10 页表 I(a) 和 I(b) 各自列出中心链路的 SINR。

## 核算

办公室中心链路的 SINR 从 Wireless InSite 的 3.80 dB 变为 2.83 dB，下降 0.97 dB。走廊中心链路则从 0.39 dB 变为 1.62 dB，上升 1.23 dB。办公室同一行的路径增益由 −48.81 dB 提升到 −38.25 dB，不能由此推断含干扰与噪声的 SINR 也上升。

## 影响与边界

表中两条视距链路不支持逐条一致提升。若只说两者平均差为正，则平均变化为 0.13 dB。这里只比较表列结果，没有判断差异是否显著或哪种仿真更符合现场。

## 原页摘图

[p. 2](../papers/WiFi.pdf#page=2)

![p. 2](../evidence/WiFi-1-p2.png)

[p. 2](../papers/WiFi.pdf#page=2)

![p. 2](../evidence/WiFi-2-p2.png)

[p. 9](../papers/WiFi.pdf#page=9)

![p. 9](../evidence/WiFi-3-p9.png)

[p. 9](../papers/WiFi.pdf#page=9)

![p. 9](../evidence/WiFi-4-p9.png)

[p. 9](../papers/WiFi.pdf#page=9)

![p. 9](../evidence/WiFi-5-p9.png)

[p. 10](../papers/WiFi.pdf#page=10)

![p. 10](../evidence/WiFi-6-p10.png)

SHA-256 · `00d33c41e8d655d7af748bc78b87a84a099f4a8250f026f2a6366a2fa8618e01`
