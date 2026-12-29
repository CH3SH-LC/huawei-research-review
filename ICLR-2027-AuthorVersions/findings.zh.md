# ICLR 2027 公开署名稿逐项核查

[会议清单](../2027.md) · [全部已核版本](reviewed.csv) · [下载明细](findings.csv) · [English](findings.en.md)

**29 份报告，共 43 组发现。** 每份报告的主问题和各补充小节分别占一行。同一小节中用同一方法查出的多处差异合并列出。按论文统计时，每个版本只计一次。

其中 2 组依赖额外假设，列在末尾。即使去掉它们，29 份稿件仍各有独立可核的问题。剔除这两组后，每份稿件按剩余问题最高影响计，一级 0 份，二级 22 份，三级 7 份。没有一项足以据此推断作者意图。

点版本号可读双语报告和原页截图，页码按存档 PDF 从 1 起算。会议归属以作者说明为限，含仅明示投稿的版本。

## 数字复算 · 13

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2612.28679v1](../ICLR-2027-AuthorVersions/reports/R261228679.md) · [50](../ICLR-2027-AuthorVersions/papers/R261228679.pdf#page=50) / [6](../ICLR-2027-AuthorVersions/papers/R261228679.pdf#page=6) / [18](../ICLR-2027-AuthorVersions/papers/R261228679.pdf#page=18) / [5](../ICLR-2027-AuthorVersions/papers/R261228679.pdf#page=5) | II | 表 32 的状态跟随案例数比图 3 分项合计少 34 | 状态跟随的分项合计 14,710，表列 14,676。另两组逐项相符。差额能否改变通过率尚不清楚。 |
| [2605.29893v2](../ICLR-2027-AuthorVersions/reports/R260529893.md) · [5](../ICLR-2027-AuthorVersions/papers/R260529893.pdf#page=5) / [4](../ICLR-2027-AuthorVersions/papers/R260529893.pdf#page=4) | II | 第一阶段的平均冗余步数与最终样本数不一致 | 最终集的 189/1,920 和 657/189 分别约为 9.8% 和 3.48。第一阶段均值仍高于第二阶段。 |
| [2609.37330v1](../ICLR-2027-AuthorVersions/reports/R260937330.md) · [22](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=22) / [5](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=5) | II | 表 13 的夜间 KID 差值无法由同一行两项分数相减得到 | 0.013 − 0.023 = −0.010，与所报 −0.008 的差距超出舍入余量。独立重评分须另报输入。 |
| [2602.10999v1](../arXiv-2026/reports/R260210999.md) · [15](../arXiv-2026/papers/R260210999.pdf#page=15) / [12](../arXiv-2026/papers/R260210999.pdf#page=12) | II | 表 9 的 29 个仓库合计 1,616 个任务，比表题少 39 个 | 29 个仓库的记录合计 1,616，距表题的 1,655 差 39。差额不能证明原始数据缺失。 |
| [2602.12876v2](../arXiv-2026/reports/R260212876.md) · [6](../arXiv-2026/papers/R260212876.pdf#page=6) / [5](../arXiv-2026/papers/R260212876.pdf#page=5) | II | 表 2 的四个平均成功率无法按图 2 的题数复算 | 五类 300 题的 110 个分项都能还原成功数。22 行有四行总分不合，人工浏览仍领先。 |
| [2607.14989v1](../arXiv-2026/reports/R260714989.md) · [8](../arXiv-2026/papers/R260714989.pdf#page=8) / [22](../arXiv-2026/papers/R260714989.pdf#page=22) / [9](../arXiv-2026/papers/R260714989.pdf#page=9) | II | 两张数据集统计表中的工具数和实体数无法按任务数复得 | 按各组任务数加权，工具均数约为 56.76 和 74.40，表列 59.0 和 68.6。同法复算表 4 的 22 行均相符。 |
| [2609.34853v1](../arXiv-2026/reports/R260934853.md) · [21](../arXiv-2026/papers/R260934853.pdf#page=21) / [20](../arXiv-2026/papers/R260934853.pdf#page=20) / [9](../arXiv-2026/papers/R260934853.pdf#page=9) / [7](../arXiv-2026/papers/R260934853.pdf#page=7) | II | 图 C.3 的存储量与排除共享存储的计量规则不相容 | 排除共享项后存储量正比于维度。22.0 MiB 翻倍后最低约 43.9 MiB，图中为 43.2。仍低于稀疏表示。 |
| [2609.34853v1](../arXiv-2026/reports/R260934853.md) · [15](../arXiv-2026/papers/R260934853.pdf#page=15) / [14](../arXiv-2026/papers/R260934853.pdf#page=14) | II | 表 C.1 沿用的 LEGaussians 均值与附录 B 的等权规则不符 | 四个场景合计 198.8，等权均值 49.7。原始基线文献也列 46.9，问题在于本稿所写的等权口径。 |
| [2609.37889v1](../arXiv-2026/reports/R260937889.md) · [22](../arXiv-2026/papers/R260937889.pdf#page=22) / [7](../arXiv-2026/papers/R260937889.pdf#page=7) | II | 表 8 默认行的六项成绩不能得到所列均值 70.67 | 六项合计 423.92，均值约 70.6533，不能得到 70.67。五行的上升趋势保留。 |
| [2611.07976v2](../arXiv-2026/reports/R261107976.md) · [7](../arXiv-2026/papers/R261107976.pdf#page=7) / [17](../arXiv-2026/papers/R261107976.pdf#page=17) / [21](../arXiv-2026/papers/R261107976.pdf#page=21) | II | 表 1 五项基线成功率无法按公开题数和单次判分口径舍入得到 | 按文中单次运行、全部题计分，830 题答对 114 或 115 题显示为 13.7% 或 13.9%。五项基线无法复算，QRAE 四项均可行。 |
| [2612.00862v1](../arXiv-2026/reports/R261200862.md) · [15](../arXiv-2026/papers/R261200862.pdf#page=15) / [5](../arXiv-2026/papers/R261200862.pdf#page=5) | II | 表 9 的高优先级记录占 30.8%，正文写作 32.4% | 171,841/558,184 约为 30.8%，比正文低 1.6 个百分点。仅涉及样本构成。 |
| [2612.16865v1](../arXiv-2026/reports/R261216865.md) · [25](../arXiv-2026/papers/R261216865.pdf#page=25) / [24](../arXiv-2026/papers/R261216865.pdf#page=24) / [23](../arXiv-2026/papers/R261216865.pdf#page=23) / [22](../arXiv-2026/papers/R261216865.pdf#page=22) / [17](../arXiv-2026/papers/R261216865.pdf#page=17) / [4](../arXiv-2026/papers/R261216865.pdf#page=4) / [28](../arXiv-2026/papers/R261216865.pdf#page=28) | II | 表 26 两行配对数采用不同的计数单位 | 先平均三种子则为 37 与 38 对，逐种子则为 111 与 114 对。表列 111 和 38。两项均值均可复算。 |
| [2511.00602v4](../arXiv-2025/reports/R251100602.md) · [8](../arXiv-2025/papers/R251100602.pdf#page=8) / [5](../arXiv-2025/papers/R251100602.pdf#page=5) / [3](../arXiv-2025/papers/R251100602.pdf#page=3) | II | 表 3 的三项有效率与文中每组 300 题的计数口径不相容 | 按多数答案逐题计分，以 300 或 900 为分母均无法还原三项有效率。过滤或其他权重会改变分母。 |

## 对照图文 · 10

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2612.35007v1](../ICLR-2027-AuthorVersions/reports/R261235007.md) · [10](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=10) / [20](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=20) / [9](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=9) | II | 图 3 有三个点低于基线，表 5 的对应增益却为正 | MATH 的两个温度和 Countdown 的一个温度在图中低于基线，表中均高于基线。最高分所在温度的排序不受影响。 |
| [2609.37330v1](../ICLR-2027-AuthorVersions/reports/R260937330.md) · [14](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=14) | III | 逐像素一致的措辞与非零平均绝对误差不相容 | 像素值完全相同必有 MAE = 0，表后给出 0.018。相关系数为 1 也不能推出相等。 |
| [2609.37330v1](../ICLR-2027-AuthorVersions/reports/R260937330.md) · [20](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=20) / [19](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=19) / [13](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=13) | II | 表 10 的对照还改变了判别器输入和损失项 | 附录还写了裁图尺寸与 RGB 损失的变化，因此读者不能把差异单独归因于解码器。 |
| [2607.19223v3](../arXiv-2026/reports/R260719223.md) · [8](../arXiv-2026/papers/R260719223.pdf#page=8) / [20](../arXiv-2026/papers/R260719223.pdf#page=20) | II | 表 1 的 GSM8K 列把 1.59 倍加粗为最佳，另一个方法为 1.60 倍 | 核对加粗字体及同列数值，1.59 倍低于 1.60 倍。跨数据集均值的优势仍在。 |
| [2609.34971v2](../arXiv-2026/reports/R260934971.md) · [7](../arXiv-2026/papers/R260934971.pdf#page=7) / [4](../arXiv-2026/papers/R260934971.pdf#page=4) / [24](../arXiv-2026/papers/R260934971.pdf#page=24) | II | 正文称单工具表示变体与原始得分相差不超过 0.10，表 8 中有两处相差 0.23 | 删除描述时，BFCL 和 AutomationBench 分数分别下降 0.23 和 0.11。附录已提及 BFCL 例外。 |
| [2609.34971v2](../arXiv-2026/reports/R260934971.md) · [28](../arXiv-2026/papers/R260934971.pdf#page=28) / [27](../arXiv-2026/papers/R260934971.pdf#page=27) | III | 同一项消融结果在表 11 中为 0.08，正文写成 0.09 | 同一消融在表里为 0.08，紧接的文字为 0.09。仅凭本文无法选择其一。 |
| [2609.39494v2](../arXiv-2026/reports/R260939494.md) · [6](../arXiv-2026/papers/R260939494.pdf#page=6) / [8](../arXiv-2026/papers/R260939494.pdf#page=8) / [9](../arXiv-2026/papers/R260939494.pdf#page=9) / [28](../arXiv-2026/papers/R260939494.pdf#page=28) | II | 表 3a 的五档更新率没有涵盖图 2a 结论所用的最高档 | 表中最高档 0.25 下五条曲线均高于零线，图中另有 0.5。须说明额外一档是否计入 1,200 次训练。 |
| [2610.06011v1](../arXiv-2026/reports/R261006011.md) · [9](../arXiv-2026/papers/R261006011.pdf#page=9) / [8](../arXiv-2026/papers/R261006011.pdf#page=8) / [7](../arXiv-2026/papers/R261006011.pdf#page=7) | II | 表 5 的接受长度在六项和五项上提高，正文分别少数一项 | 两种温度下逐列数得 6 项与 5 项提高，正文写 5 项与 4 项。平均优势仍在，另有基线来源表述差异。 |
| [2610.20538v1](../arXiv-2026/reports/R261020538.md) · [10](../arXiv-2026/papers/R261020538.pdf#page=10) / [26](../arXiv-2026/papers/R261020538.pdf#page=26) / [27](../arXiv-2026/papers/R261020538.pdf#page=27) / [31](../arXiv-2026/papers/R261020538.pdf#page=31) / [25](../arXiv-2026/papers/R261020538.pdf#page=25) | II | 三项基线分数在主表与附录中不同，HTML 最低错误率也被同时归给两个模型 | TSVGen 的 62.17 与 67.28 会反转部分基线次序，仍低于 PrismaCoder-35B 的 70.72。HTML 两项错误率为 11.11% 和 19.44%。 |
| [2610.24791v3](../arXiv-2026/reports/R261024791.md) · [10](../arXiv-2026/papers/R261024791.pdf#page=10) / [17](../arXiv-2026/papers/R261024791.pdf#page=17) / [18](../arXiv-2026/papers/R261024791.pdf#page=18) | III | 两处消融分析对音频质量指标 AQ 的分类不一致 | 第 10 页称 AQ 为跨模态指标，第 18 页称单模态。第 17 页定义取音频质量分。 |

## 外部记录对照 · 3

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2609.35257v1](../ICLR-2027-AuthorVersions/reports/R260935257.md) · [32](../ICLR-2027-AuthorVersions/papers/R260935257.pdf#page=32) / [33](../ICLR-2027-AuthorVersions/papers/R260935257.pdf#page=33) / [27](../ICLR-2027-AuthorVersions/papers/R260935257.pdf#page=27) / [8](../ICLR-2027-AuthorVersions/papers/R260935257.pdf#page=8) / [9](../ICLR-2027-AuthorVersions/papers/R260935257.pdf#page=9) | II | 表 29 的 12 项结果中，8 项对应五个随机种子，附录 H.2 写的是三个 | 八格各有十组三种子组合，无一能同时还原均值和标准差。五种子记录能还原。配置文件也列出一处精度例外。 |
| [2607.18060v3](../arXiv-2026/reports/R260718060.md) · [6](../arXiv-2026/papers/R260718060.pdf#page=6) / [7](../arXiv-2026/papers/R260718060.pdf#page=7) | II | 表 1 中两条基线的总分不符合表注的统一加权规则 | 按官方七组实例数加权，两行得 70.459% 和 49.961%，表列 71.4% 和 51.5%。RoboHarness 仍领先。 |
| [2612.03336v1](../arXiv-2026/reports/R261203336.md) · [13](../arXiv-2026/papers/R261203336.pdf#page=13) / [16](../arXiv-2026/papers/R261203336.pdf#page=16) / [3](../arXiv-2026/papers/R261203336.pdf#page=3) / [9](../arXiv-2026/papers/R261203336.pdf#page=9) | III | SWE-rebench 与 SWE-smith 的论文集年份均为 2025，参考文献写成了 2026 | 两项书目写 2026 年。NeurIPS 卷次及出版方 DOI 记录均指向 2025 年。 |

## 数学检验 · 5

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2612.40324v1](../ICLR-2027-AuthorVersions/reports/R261240324.md) · [19](../ICLR-2027-AuthorVersions/papers/R261240324.pdf#page=19) / [7](../ICLR-2027-AuthorVersions/papers/R261240324.pdf#page=7) / [17](../ICLR-2027-AuthorVersions/papers/R261240324.pdf#page=17) / [20](../ICLR-2027-AuthorVersions/papers/R261240324.pdf#page=20) / [22](../ICLR-2027-AuthorVersions/papers/R261240324.pdf#page=22) | II | 算法 1 在查询矩阵正定时仍可能把零向量除以零 | 可构造二阶矩为 I/2 的查询，使第 5 行的方向向量为零。后算权重无法避免这一次除零。未测试实现。 |
| [2609.37330v1](../ICLR-2027-AuthorVersions/reports/R260937330.md) · [21](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=21) / [22](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=22) / [8](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=8) | II | 检测得分 0.153 不能说明仅保留了约六分之一的物体 | 962 个框里分别匹配 153 个或全部匹配，改变误检数即可让两种情形的 AP 均显示为 0.153。实际匹配率未知。 |
| [2610.11833v1](../ICLR-2027-AuthorVersions/reports/R261011833.md) · [31](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=31) / [6](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=6) / [5](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=5) / [10](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=10) / [32](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=32) | II | 命题 2 的条件允许多个频率同时发散，证明却断言一个频率占据全部能量 | 取 P = 5 时，四个非零频率可同时发散，各占四分之一。证明须处理并列。报告另核对移位符号与计数。 |
| [2610.11833v1](../ICLR-2027-AuthorVersions/reports/R261011833.md) · [10](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=10) / [3](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=3) / [4](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=4) / [29](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=29) / [30](../ICLR-2027-AuthorVersions/papers/R261011833.pdf#page=30) | II | 固定噪声题数时，已知本题干净会改变邻题被替换的概率 | 固定替换 m 题且本题干净，其他位置的概率是 m/(P²−1)。独立逐题替换时结论会不同。 |
| [2511.00602v4](../arXiv-2025/reports/R251100602.md) · [16](../arXiv-2025/papers/R251100602.pdf#page=16) / [22](../arXiv-2025/papers/R251100602.pdf#page=22) | II | 图 8 标为有效的题目同时给出了固定人数和增长率 | 每季固定增加 10 人与每季新增人数按 10% 递增不能同时持续成立。只核图示例题。 |

## 引文、标注与措辞 · 10

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2606.19939v3](../ICLR-2027-AuthorVersions/reports/R260619939.md) · [4](../ICLR-2027-AuthorVersions/papers/R260619939.pdf#page=4) / [9](../ICLR-2027-AuthorVersions/papers/R260619939.pdf#page=9) | III | 词元示例被写成表 3，实际位于图 3 | 沿正文链接会到消融表。词元示例在第 4 页图 3。 |
| [2612.35007v1](../ICLR-2027-AuthorVersions/reports/R261235007.md) · [13](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=13) / [14](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=14) / [15](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=15) / [3](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=3) / [4](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=4) / [6](../ICLR-2027-AuthorVersions/papers/R261235007.pdf#page=6) | III | 附录把负对数概率写成了对数概率，又把 χ² 的平方根称为 χ² | 对照证明中的定义和标题，核对负号与平方根。问题限于术语与记号。 |
| [2612.37562v1](../ICLR-2027-AuthorVersions/reports/R261237562.md) · [26](../ICLR-2027-AuthorVersions/papers/R261237562.pdf#page=26) / [6](../ICLR-2027-AuthorVersions/papers/R261237562.pdf#page=6) | III | 表 17 的词错率说明指向了未列词错率的表 1 | 表 1 的六项语音与歌声指标不含 WER。无法据此判断作者原想引用哪张表。 |
| [2612.39032v1](../ICLR-2027-AuthorVersions/reports/R261239032.md) · [8](../ICLR-2027-AuthorVersions/papers/R261239032.pdf#page=8) / [7](../ICLR-2027-AuthorVersions/papers/R261239032.pdf#page=7) | III | 图 5 的数据集缩写少了末尾的 B | 图内写 OLHWD，图题和表 1 写 OLHWDB。没有证据表明数据集用错。 |
| [2609.37330v1](../ICLR-2027-AuthorVersions/reports/R260937330.md) · [19](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=19) / [20](../ICLR-2027-AuthorVersions/papers/R260937330.pdf#page=20) | III | 表 9 没有正文指向的 23 层解码器重建结果 | 表 9 列出的四项均未给出正文所指的 23 层重建结果。 |
| [2610.05066v4](../ICLR-2027-AuthorVersions/reports/R261005066.md) · [1](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=1) / [3](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=3) / [13](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=13) | III | 两处背景引文分别指向逆合成预测和语言模型解码论文 | 按作者和年份后缀追索的两条文献与正文举例的用途不符。未推断应替换的论文。 |
| [2610.05066v4](../ICLR-2027-AuthorVersions/reports/R261005066.md) · [9](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=9) / [27](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=27) / [6](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=6) / [14](../ICLR-2027-AuthorVersions/papers/R261005066.pdf#page=14) | III | 同一项基线在图中写成 RGG，在表和方法中写成 RCG | 两图共八个子图用 RGG，表 2 和正文用 RCG。 |
| [2609.34853v1](../arXiv-2026/reports/R260934853.md) · [9](../arXiv-2026/papers/R260934853.pdf#page=9) | III | 图 3 有两个查询，正文称有三个 | 图中两行是两个查询，三列代表三种方法。 |
| [2609.35249v1](../arXiv-2026/reports/R260935249.md) · [16](../arXiv-2026/papers/R260935249.pdf#page=16) / [6](../arXiv-2026/papers/R260935249.pdf#page=6) / [7](../arXiv-2026/papers/R260935249.pdf#page=7) / [11](../arXiv-2026/papers/R260935249.pdf#page=11) | III | 表 VIII 缺少正文承诺的 Spatial Forcing 逐任务成绩 | 表 VIII 列七组明细，缺少 Spatial Forcing。不能用它核对所报的 66.2% 和 58.9%。 |
| [2511.00602v4](../arXiv-2025/reports/R251100602.md) · [4](../arXiv-2025/papers/R251100602.pdf#page=4) / [24](../arXiv-2025/papers/R251100602.pdf#page=24) | III | 题目标签在打分说明和生成提示词中写法不同 | 计分说明用 question 标签，提示词用 problem。报告对照了公开解析代码。 |

## 依赖额外假设 · 2

| 版本及页码 | 层级 | 发现 | 核验及边界 |
|---|---|---|---|
| [2606.19939v3](../ICLR-2027-AuthorVersions/reports/R260619939.md) · [8](../ICLR-2027-AuthorVersions/papers/R260619939.pdf#page=8) / [18](../ICLR-2027-AuthorVersions/papers/R260619939.pdf#page=18) / [19](../ICLR-2027-AuthorVersions/papers/R260619939.pdf#page=19) | II | 按全测试集逐式计一次，表 2 有三项命中率无法复算 | 7,644 道题各计一次时，4,060 和 4,061 次命中分别显示为 53.11% 和 53.13%。三项疑点都能由两轮等权平均解释。 |
| [2511.00602v4](../arXiv-2025/reports/R251100602.md) · [19](../arXiv-2025/papers/R251100602.pdf#page=19) / [17](../arXiv-2025/papers/R251100602.pdf#page=17) / [5](../arXiv-2025/papers/R251100602.pdf#page=5) | II | 表 6 中 OpenSIR 的 MATH 种子变体均值无法从七项成绩等权复算 | 按七项等权平均，207.80/7 约为 29.69，表列 29.72。若另有权重，需给出定义。 |
