# FAST 2026 论文核查

[English](index.en.md) · [出版目录](https://www.usenix.org/conference/fast26/technical-sessions) · [核验方法](VERIFY.md)

以下核查以 USENIX 论文集正式版为准。页码从 PDF 封面计为第 1 页。五篇分别涉及生成耗时、图注与判据、时延分解、检查点损耗和带宽算例。

## 二级 · Towards Condensed and Efficient Read-Only File System via Sort-Enhanced Compression

[表 3 六个镜像的总生成耗时降幅都低于正文列出的下限](reports/RubikFS.zh.md)

[PDF](papers/RubikFS.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/huang) · [Python](checks/RubikFS.py)

## 二级 · CacheSlide: Unlocking Cross Position-Aware KV Cache Reuse for Accelerating LLM Serving

[图 10 把相对 PromptCache 的首词元等待时间方向写反](reports/CacheSlide.zh.md)

[PDF](papers/CacheSlide.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/liu-yang) · [Python](checks/CacheSlide.py)

## 二级 · RosenBridge: A Framework for Enabling Express I/O Paths Across the Virtualization Boundary

[表 1 的五项时延比合计少 12.5 微秒，图 14 的降幅范围也与正文不符](reports/RosenBridge.zh.md)

[PDF](papers/RosenBridge.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/qiu) · [Python](checks/RosenBridge.py)

## 二级 · Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations

[38B 未启用 ZeRO 时，AITurbo 的 XPU 时间损耗高于文中 Gemini 对照](reports/AITurbo.zh.md)

[PDF](papers/AITurbo.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/hao) · [Python](checks/AITurbo.py)

## 二级 · Cost-efficient Archive Cloud Storage with Tape: Design and Deployment

[换带算例中，80 秒乘以 360 MB/s 应为 28.8 GB](reports/TapeOBS.zh.md)

[PDF](papers/TapeOBS.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/wang) · [Python](checks/TapeOBS.py)

