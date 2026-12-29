[返回目录](../README.md) · [English](Blowfish.en.md) · 三级

# 按文中给出的单页基线，回收与恢复的降幅顺序相反

**Blowfish: Elastic Virtual Machine Memory for Disaggregated Memory**

Yulong Zhang, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Yilong Luo and Diyu Zhou, SCS, Peking University, China; Quan Chen, Shanghai Jiao Tong University; Quanxi Li, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Mosong Zhou, Lei Zhu, Senbo Fu, and Qian Peng, Huawei Cloud; Huimin Cui and Xiaobing Feng, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences; Tao Xie, SCS, Peking University, China; Chenxi Wang, SKLP, Institute of Computing Technology, CAS and University of Chinese Academy of Sciences

[OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/zhang-yulong) · [完整原件](../papers/Blowfish.pdf) · [出版方原文](https://www.usenix.org/system/files/osdi26-zhang-yulong.pdf) · [Python](../checks/Blowfish.py)

## 署名与出处

第 1 页列 Mosong Zhou、Lei Zhu、Senbo Fu 和 Qian Peng 的单位为 Huawei Cloud。

## 原文定位

第 5–6 页 §3.2.2 讨论客户机换页，给出 HyperAlloc-4K 回收、恢复单个 4 KB 冷页分别耗时 36、21 微秒。第 10 页以 -G 表示客户机换页版本。第 14 页图 11(a) 下文把 Blowfish 的 14.5、9.8 微秒对应到相对 HyperAlloc-4K-G 降低 53%、60%。第 2 页摘要和第 15 页结论按回收、恢复顺序列出 2.48 和 2.14 倍。

## 核算

按上述基线，回收降幅为 1−14.5/36≈59.72%，恢复降幅为 1−9.8/21≈53.33%。旧时延除以新时延依次为 2.48、2.14，正好吻合摘要。即使单独按这两个倍率换算，降幅仍依次约为 60%、53%。

## 影响与边界

这里核对的是同一组单页结果的标注顺序。若第 14 页另用一组未列出的基线，按 53%、60% 反推则需约 30.85、24.50 微秒，不能用第 6 页数字复算。两种操作都有改善，不能据此否定时延下降。

## 原页摘图

[p. 1](../papers/Blowfish.pdf#page=1)

![p. 1](../evidence/Blowfish-1-p1.png)

[p. 2](../papers/Blowfish.pdf#page=2)

![p. 2](../evidence/Blowfish-2-p2.png)

[p. 5](../papers/Blowfish.pdf#page=5)

![p. 5](../evidence/Blowfish-3-p5.png)

[p. 6](../papers/Blowfish.pdf#page=6)

![p. 6](../evidence/Blowfish-4-p6.png)

[p. 10](../papers/Blowfish.pdf#page=10)

![p. 10](../evidence/Blowfish-5-p10.png)

[p. 14](../papers/Blowfish.pdf#page=14)

![p. 14](../evidence/Blowfish-6-p14.png)

[p. 15](../papers/Blowfish.pdf#page=15)

![p. 15](../evidence/Blowfish-7-p15.png)

SHA-256 · `315c152e2a6ac438fd1351c437b50fb151e8f954fc91b0e40f97ea94a6bca992`
