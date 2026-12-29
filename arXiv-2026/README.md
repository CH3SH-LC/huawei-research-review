# 2026 年 · 华为署名预印本核查

[English](index.en.md)　·　[首页](../README.md)　·　[数据](confirmed.csv)　·　[原文和来源](sources.csv)　·　[离线核验](VERIFY.md)

本组只核查所列版本的署名预印本。报告不判断会议归属、录用或发表状态。

本组未计入会议和期刊统计。

每篇按影响最大的确证问题计一次。核查未判断作者动机，也不能据此认定学术不端。

| 版本说明 | I | II | III | 合计 |
|---|---:|---:|---:|---:|
| 其他署名预印本 | 0 | 14 | 4 | 18 |
| 全部 | 0 | 14 | 4 | 18 |

I · 主要结论须修正或补充条件

II · 局部实质问题

III · 标注、引文或排印问题

## 其他署名预印本

| 层级 | 署名稿与报告 | 可核实问题 | 材料 |
|---|---|---|---|
| II | [CLI-Gym: Scalable CLI Task Generation via Agentic Environment Inversion](reports/R260210999.md)<br>2602.10999v1 | 表 9 的 29 个仓库合计 1,616 个任务，比表题少 39 个 | [PDF](papers/R260210999.pdf) · [核验](checks/R260210999.py) |
| II | [IMUG-Bench: Benchmarking Unified Multimodal Models on Interleaved Understanding and Generation](reports/R260609169.md)<br>2606.09169v1 | 表 5 有五项任务只列单一输出模态，与“每个样本”图文交错的描述不符 | [PDF](papers/R260609169.pdf) · [核验](checks/R260609169.py) |
| II | [OmniOPSD: Rationale-Privileged On-Policy Self-Distillation for Affective Computing](reports/R260615920.md)<br>2606.15920v3 | 表 1 的 OPPO 九项均分与列出的分数不符 | [PDF](papers/R260615920.pdf) · [核验](checks/R260615920.py) |
| II | [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](reports/R260719223.md)<br>2607.19223v3 | 按数据集逐项看，表 1 和表 8 各有一项未取得正文所述的加速优势 | [PDF](papers/R260719223.pdf) · [核验](checks/R260719223.py) |
| II | [AVSG: Accelerated Vectorized Sparse Gather for Efficient KV Cache Offload in Sparse-Attention LLM Serving](reports/R260937538.md)<br>2609.37538v2 | 表 2 的每芯片显存使用差约为 2.50 GB，正文写约 4 GB | [PDF](papers/R260937538.pdf) · [核验](checks/R260937538.py) |
| II | [ReCAP: Retrieval-Guided Capability Reuse for Multimodal Continual Instruction Tuning](reports/R260937889.md)<br>2609.37889v1 | 表 8 默认行的六项成绩不能得到所列均值 70.67 | [PDF](papers/R260937889.pdf) · [核验](checks/R260937889.py) |
| II | [D-Loop: Looped Diffusion Drafting for Speculative Decoding](reports/R261006011.md)<br>2610.06011v1 | 表 5 的接受长度在六项和五项上提高，正文分别少数一项 | [PDF](papers/R261006011.pdf) · [核验](checks/R261006011.py) |
| II | [Kronecker Product Attention: Memory-Efficient KV Compression via Structured Factorization](reports/R261012657.md)<br>2610.12657v1 | 式 (10) 下头数拆分越不均衡，压缩倍数并不总是越高 | [PDF](papers/R261012657.pdf) · [核验](checks/R261012657.py) |
| II | [CrossPortrait: Cross-Species Portrait Animation via Adversarial Motion Alignment](reports/R261017532.md)<br>2610.17532v2 | 按文中计票规则，部分偏好结果已至少需要 571 次比较，超过所报 500 次 | [PDF](papers/R261017532.pdf) · [核验](checks/R261017532.py) |
| II | [PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis](reports/R261020538.md)<br>2610.20538v1 | 三项基线分数在主表与附录中不同，HTML 最低错误率也被同时归给两个模型 | [PDF](papers/R261020538.pdf) · [核验](checks/R261020538.py) |
| II | [O$^2$PD: Overlap-Gated On-Policy Distillation on Reliable Prefix](reports/R261107731.md)<br>2611.07731v1 | ESR 在第二组低于 OPD，算法 1 也漏掉了前缀损失的累加 | [PDF](papers/R261107731.pdf) · [核验](checks/R261107731.py) |
| II | [QRAE: Query-Relevant Attention Entropy for Context Compression in DeepSearch Agents](reports/R261107976.md)<br>2611.07976v2 | 表 1 五项基线成功率无法按公开题数和单次判分口径舍入得到 | [PDF](papers/R261107976.pdf) · [核验](checks/R261107976.py) |
| II | [RegimeCouncil: Paired-Evidence Routing For Memory Conflict Governance In LLM Agents](reports/R261122113.md)<br>2611.22113v4 | 正文给出的刷新间隔增益范围漏掉两轮刷新时的结果 | [PDF](papers/R261122113.pdf) · [核验](checks/R261122113.py) |
| II | [From Rewarding What Models Say to How They Think: Attention Process Reward Model for LLM Reinforcement Learning](reports/R261130627.md)<br>2611.30627v1 | 表 7 对注意力建模增益的说明混用了两行结果 | [PDF](papers/R261130627.pdf) · [核验](checks/R261130627.py) |
| III | [Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias](reports/R260934971.md)<br>2609.34971v2 | 同一项消融结果在表 11 中为 0.08，正文写成 0.09 | [PDF](papers/R260934971.pdf) · [核验](checks/R260934971.py) |
| III | [Discrete Annotation, Continuous Preference: Rethinking Supervision for Accurate and Generalizable Aesthetic Image Cropping](reports/R261000582.md)<br>2610.00582v1 | 表 4 将可选一至三项的入选率写成了唯一最佳率 | [PDF](papers/R261000582.pdf) · [核验](checks/R261000582.py) |
| III | [Adaptive Look, Flexible Thought: Learning How and How Long to Think in Multimodal Reasoning](reports/R261015810.md)<br>2610.15810v1 | 表 1 两列的粗体和下划线没有按分数排名 | [PDF](papers/R261015810.pdf) · [核验](checks/R261015810.py) |
| III | [UniAVC: Unified Audio-Video Creation via Progressive Training and Asymmetric Scheduling](reports/R261024791.md)<br>2610.24791v3 | 两处消融分析对音频质量指标 AQ 的分类不一致 | [PDF](papers/R261024791.pdf) · [核验](checks/R261024791.py) |
