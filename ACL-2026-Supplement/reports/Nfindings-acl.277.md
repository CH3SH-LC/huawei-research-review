[中文目录](../README.md) · [English index](../index.en.md) · [ACL 2026 · Findings](https://aclanthology.org/2026.findings-acl.277/)

# UCoder: Unsupervised Code Generation by Internal Probing of Large Language Models

**二级 · 局部实质问题  /  Tier 2 · Substantive local issue**

[首页署名 / Author affiliation](../originals/Nfindings-acl.277.pdf#page=1)　Ensheng Shi² · Huawei

[完整原文 / Full PDF](../originals/Nfindings-acl.277.pdf)　[p. 4](../originals/Nfindings-acl.277.pdf#page=4) · [p. 6](../originals/Nfindings-acl.277.pdf#page=6)

[复算代码 / Recalculate](../checks/Nfindings-acl.277.py) · [核验方法 / Verification](../VERIFY.md)

## 14B 与 32B 在两个代码基准上均落后于同规模指令模型

第 6 页左下称 UCoder 在 7B、14B、32B 三种规模的 MBPP+、BigCodeBench-Complete 和 FullStackBench 上均追平或超过 Qwen2.5-Coder-Instruct。第 4 页表 1 的 14B FullStackBench 为 52.52 对 55.28，32B 为 53.35 对 56.88，分别低 2.76 和 3.53 个百分点。BigCodeBench-Complete 的 Full 与 Hard 两列也都是 14B 和 32B 落后。

7B 在以上四列领先，MBPP+ 一列在三种规模都领先。反例限制了比同规模指令模型更强的适用范围，与是否优于未经迭代的初始模型是两个问题。

## Both 14B and 32B trail the corresponding instruction model on two coding benchmarks

The lower left of p. 6 says UCoder matches or exceeds Qwen2.5-Coder-Instruct at all three scales on MBPP+, BigCodeBench-Complete and FullStackBench. Table 1 (p. 4) gives 52.52 versus 55.28 for 14B and 53.35 versus 56.88 for 32B on FullStackBench, deficits of 2.76 and 3.53 points. Both larger models also trail on the Full and Hard columns of BigCodeBench-Complete.

The 7B model leads on all four columns considered here. MBPP+ favors UCoder at all three scales. These exceptions concern the comparison with an instruction model of the same size, independently of changes from the initial checkpoint.

[出版卷 / Volume XML](https://github.com/acl-org/acl-anthology/blob/master/data/xml/2026.findings.xml) · pp. 5642-5655 · CRC32 b5f54ba1

---

[ACL Anthology PDF](https://aclanthology.org/2026.findings-acl.277.pdf) · [来源表 / Sources](../sources.csv)

SHA-256 `9066b27d0d37b873205c50cccffc6a80cc6a050f176c84b9b2cfc8b6ef9de5be`
