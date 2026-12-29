[返回目录](../README.md) · [English](RealisticTritonBench.en.md) · 二级

# 表 4 的新内核补丁平均应用率高出约 1.21 个百分点

**RealisticTritonBench: A Benchmark for Triton-Kernel Generation in Real-World AI Frameworks**

Jinjun Huang, Zhongzhen Wen, Tongtong Xu, Meng Yan, Xin Xia, Zhongxin Liu

[ASE 2026 · pp. 2037–2049](https://doi.org/10.1145/3832783.3837457) · [完整原件](../papers/RealisticTritonBench.pdf) · [原件来源](https://yanmeng.github.io/papers/ASE262.pdf) · [Python](../checks/RealisticTritonBench.py)

[同题版本 / Related version · arXiv:2608.12004v1](https://arxiv.org/abs/2608.12004v1)

## 署名与出处

第 1 页列 Tongtong Xu 的单位为 Huawei 的 Software Engineering Application Technology Laboratory。核查件为作者托管的 ASE 2026 排版本，出版页 2037–2049。同题 arXiv:2608.12004v1 第 9 页也有相同汇总，本篇只计一次。

## 原文定位

第 6 页将 Applied 定义为补丁应用成功率。第 8 页说明新内核任务共 11 项。第 9 页表 4 的 New-kernel 分组列出五个模型，该列平均值写为 93.94%。

## 核算

五行依次为 81.81%、90.90%、90.90%、100.0%、100.0%，等权平均为 92.722%。若前几项采用截断，最接近的整数成功数依次为 9、10、10、11、11。合计 51/55≈92.727%。更直接地，93.94% 对应 51.667 个成功，任何整数除以 55 再四舍五入到两位小数都不可能得到这一百分数。

## 影响与边界

按显示值或按相同任务数合并，都不能得到表中的平均值。这里核对补丁能否应用，不改动测试通过率和完整任务成功率。

## 原页摘图

[p. 1](../papers/RealisticTritonBench.pdf#page=1)

![p. 1](../evidence/RealisticTritonBench-1-p1.png)

[p. 1](../papers/RealisticTritonBench.pdf#page=1)

![p. 1](../evidence/RealisticTritonBench-2-p1.png)

[p. 6](../papers/RealisticTritonBench.pdf#page=6)

![p. 6](../evidence/RealisticTritonBench-3-p6.png)

[p. 6](../papers/RealisticTritonBench.pdf#page=6)

![p. 6](../evidence/RealisticTritonBench-4-p6.png)

[p. 8](../papers/RealisticTritonBench.pdf#page=8)

![p. 8](../evidence/RealisticTritonBench-5-p8.png)

[p. 9](../papers/RealisticTritonBench.pdf#page=9)

![p. 9](../evidence/RealisticTritonBench-6-p9.png)

SHA-256 · `4075a7e23a5e2294b24694dfd7e84782a850d4517418d427da4296112435e05e`
