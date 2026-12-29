[返回目录](../README.md) · [English](GR00T.en.md) · 三级

# GR00T N1 的输入帧尺寸与 NVIDIA 模型卡不符

**Physical Artificial Intelligence in Consumer Electronics**

Haiwei Dong, Jun Yang

[IEEE Consumer Electronics Magazine 15(1), 2026 · HAL v2](https://doi.org/10.1109/mce.2025.3588306) · [完整原件](../papers/GR00T.pdf) · [原件来源](https://hal.science/hal-05249068/document) · [Python](../checks/GR00T.py)

[NVIDIA GR00T-N1-2B · input format](https://huggingface.co/nvidia/GR00T-N1-2B/blob/fc879581ca32f4f6d6e02cf0cc80452f6b0c3873/README.md#L70)

## 署名与出处

HAL 版本 hal-05249068v2 的 PDF 第 2 页列 Haiwei Dong 同时任职于渥太华大学和华为加拿大。只核对这份稿件中的举例。

## 原文定位

PDF 第 4 页左栏下部描述 20 亿参数的 GR00T N1，右栏列参考文献 [5]。NVIDIA 发布的 GR00T-N1-2B 模型卡固定版本第 70 行列出视觉输入格式。

## 核算

稿件写 RGB 视频输入是 256×256 像素，模型卡写 224×224。二者每帧分别有 65536 和 50176 个像素，相差 15360 个。像素计数尚未乘以通道数。

## 影响与边界

相机原始帧可以在预处理时缩放。若 256 指预处理前的尺寸，仍需交代这一步。这里仅核对模型输入规格，不推断运行时显存消耗或边缘部署效果。

## 原页摘图

[p. 2](../papers/GR00T.pdf#page=2)

![p. 2](../evidence/GR00T-1-p2.png)

[p. 4](../papers/GR00T.pdf#page=4)

![p. 4](../evidence/GR00T-2-p4.png)

[p. 4](../papers/GR00T.pdf#page=4)

![p. 4](../evidence/GR00T-3-p4.png)

SHA-256 · `b2391264940eb450213b0d00c798ac6b35f7f66dd9f0e30f8b11465d688d24fc`
