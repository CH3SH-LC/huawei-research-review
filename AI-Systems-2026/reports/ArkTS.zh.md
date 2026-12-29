[返回目录](../README.md) · [English](ArkTS.en.md) · 二级

# 指定的 ArkTS-Test 文件只有指令列，没有单列参考实现

**Automating code generation for a new ecosystem: establishing baselines with large language model based code generation for ArkTS and HarmonyOS**

Mehmet Cem Aytekin, Fatma Gizem Çallı, Mustafa Umut Demirezen

[Automated Software Engineering 33(2), 2026 · Research Square v1 (2025)](https://doi.org/10.1007/s10515-026-00599-9) · [完整原件](../papers/ArkTS.pdf) · [原件来源](https://www.researchsquare.com/article/rs-7362986/latest.pdf) · [Python](../checks/ArkTS.py)

[Research Square v1](https://doi.org/10.21203/rs.3.rs-7362986/v1) · [README](https://github.com/cemaytekin/llm-finetuning-arkts/blob/2ee96450843fa43c4b492e2febb6ad8dabfe8433/README.md#L12) · [CSV](https://github.com/cemaytekin/llm-finetuning-arkts/blob/2ee96450843fa43c4b492e2febb6ad8dabfe8433/arkTS_test_data.csv) · [Offline summary](../sources/ArkTS.json)

## 署名与出处

Research Square 首页列 Mehmet Cem Aytekin 和 Mustafa Umut Demirezen 所属单位为华为土耳其研发中心。作者按 PDF 第 2 页抄录。所核 v1 发布于 2025 年 9 月 4 日，封面另列 2026 年对应出版记录。

## 原文定位

第 7 页说明每条记录包含自然语言指令和参考实现。第 31 至 32 页附录 A.1 称仓库公开了完整配对。项目提交 2ee96450843fa43c4b492e2febb6ad8dabfe8433 的 README 第 12 行将 arkTS_test_data.csv 指为包含 100 对样例的文件。

## 核算

按 CSV 规则解析文件，表头只有 instruction。其后 100 条记录的字段数均为 1。个别指令本身可以带有代码片段，但文件没有逐题单列的参考实现。附录中的文件摘要记录每行列数。另下载所链 CSV 原字节后，可运行 python checks/ArkTS.py papers/ArkTS.pdf 路径名 复查 SHA-256 和每条记录。

## 影响与边界

论文明确表示生成阶段不向模型提供答案，隐藏参考答案本身不妨碍这一设计。问题是指定文件不包含向读者声明已公开的配对数据，无法据此核查参考实现的复杂度和范围。这里不判断作者是否另存答案或模型是否曾见过答案。

## 原页摘图

[p. 1](../papers/ArkTS.pdf#page=1)

![p. 1](../evidence/ArkTS-1-p1.png)

[p. 1](../papers/ArkTS.pdf#page=1)

![p. 1](../evidence/ArkTS-2-p1.png)

[p. 7](../papers/ArkTS.pdf#page=7)

![p. 7](../evidence/ArkTS-3-p7.png)

[p. 31](../papers/ArkTS.pdf#page=31)

![p. 31](../evidence/ArkTS-4-p31.png)

[p. 32](../papers/ArkTS.pdf#page=32)

![p. 32](../evidence/ArkTS-5-p32.png)

SHA-256 · `929a204a961cda7cc9d66fbfc6e2382d3a9aa6d2884f29109a9006ded9f5509e`
