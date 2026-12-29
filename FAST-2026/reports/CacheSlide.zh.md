[返回目录](../README.md) · [English](CacheSlide.en.md) · 二级

# 图 10 把相对 PromptCache 的首词元等待时间方向写反

**CacheSlide: Unlocking Cross Position-Aware KV Cache Reuse for Accelerating LLM Serving**

Yang Liu, Yunfei Gu, Liqiang Zhang, Chentao Wu, Guangtao Xue, Jie Li, Minyi Guo, Junhao Hu, Jie Meng

[FAST 2026](https://www.usenix.org/conference/fast26/presentation/liu-yang) · [完整原件](../papers/CacheSlide.pdf) · [出版方原文](https://www.usenix.org/system/files/fast26-liu-yang.pdf) · [Python](../checks/CacheSlide.py)

## 署名与出处

第 1 页列 Jie Meng 的单位为 Huawei Cloud。

## 原文定位

第 11 页图 10 图注称相对 PromptCache，CacheSlide 的首词元等待时间（TTFT）缩短了 1.12–2.45 倍。横轴是时间，单位为秒。第 6 页给出 CKSim 的余弦定义，第 9 页算法 2 第 13–16 行及两栏文字说明移除条件。

## 核算

逐个看九个面板，红星都在浅蓝三角右边，即等待更久，纵向得分也更高。取原始 2249×873 位图中两种实色像素的水平范围中点，红星相对三角分别向右约 70.5、20、51.5、97、25、99.5、17.5、10、24.5 像素，顺序为从左到右、从上到下。另一个方向问题在算法 2，文字把 CKSim 低于 0.12 解释为已充分收敛。取单头、两个正交单位向量，余弦为 0，平方距离为 2，却满足移除条件。完全相同的单位向量余弦为 1，反而不满足。左栏还说从 S 和 Sₖ 同时移除并补入偏差最大的一项，伪代码只从 Sₖ 删除，随后把 Sₖ 赋为补集，不能保证选中数恒定。

## 影响与边界

图中体现出速度和得分的取舍，不能同时据此声称相对 PromptCache 两者都改善。阈值与集合更新的问题限于印出的判据和解释，不能据此认定实际程序如何执行。

## 原页摘图

[p. 1](../papers/CacheSlide.pdf#page=1)

![p. 1](../evidence/CacheSlide-1-p1.png)

[p. 11](../papers/CacheSlide.pdf#page=11)

![p. 11](../evidence/CacheSlide-2-p11.png)

[p. 11](../papers/CacheSlide.pdf#page=11)

![p. 11](../evidence/CacheSlide-3-p11.png)

[p. 6](../papers/CacheSlide.pdf#page=6)

![p. 6](../evidence/CacheSlide-4-p6.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-5-p9.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-6-p9.png)

[p. 9](../papers/CacheSlide.pdf#page=9)

![p. 9](../evidence/CacheSlide-7-p9.png)

SHA-256 · `45d679439d68a9ec133dfe386467fe091bbce3330b641a6b03ebe3e8fbaee927`
