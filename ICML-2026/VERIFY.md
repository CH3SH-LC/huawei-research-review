# 复核与复算方法 · Verification

[中文索引](README.md) · [English index](index.en.md) · [Offline search](index.html) · [Sources](sources.csv) · [External references](upstream.csv) · [Checksums](SHA256SUMS.txt)

## 计数范围 · Counting rules

[问题清单](confirmed.csv)只列有确定问题的论文。[学术讨论](discussions.csv)单列 370 和 371，回应作者明确提出的假说或猜想，不计入问题论文。两类材料都可复算。[题录](sources.csv)和 [manifest.json](manifest.json) 的 kind 字段区分 finding 与 discussion，讨论的 tier 为空。

The [findings list](confirmed.csv) excludes the two [academic discussions](discussions.csv). Reports 370 and 371 address explicit hypotheses or conjectures and have no tier. Both categories are verifiable. The kind field in [sources.csv](sources.csv) and [manifest.json](manifest.json) separates findings from discussions.

## 离线核对

进入 ICML-2026 目录。直接打开 [index.html](index.html) 可按作者、题名与报告内容检索。查看[复算输出](verification.txt)或运行下方命令。已安装依赖时跳过安装命令。复核环境为 Python 3.13，依赖版本见 [requirements.txt](requirements.txt)。请保留 Python 断言，勿使用 `-O`。脚本不需要 GPU、模型、数据集或第三方训练程序。

```sh
python -m pip install -r requirements.txt
python verify.py
python verify.py 189 480
```

1. 在报告页首核对论文题名、PMLR 卷内页码和首页的作者上标。报告只列一组足以辨认署名关系的作者与单位，姓名后数字是原文单位序号。单位名称可省略地址。证据页从 PDF 首页按 1 起算，含附录。预览器不支持页码链接时请在完整原件中输入页数。
2. 核对 [manifest.json](manifest.json) 和 [sources.csv](sources.csv)。未指定编号时遍历全部报告。指定编号仍检查 [SHA256SUMS.txt](SHA256SUMS.txt) 中的全部文件，再单独核对选定论文的 PDF、页数、首页文字和证据页文本。文本先经 NFKD 分解、仅保留字母和数字并转小写，再按 UTF-8 计算 SHA-256。此步骤对齐版本和定位，不能辨别负号、列序或图例颜色。u65 的原档未改动。只需对读第 6 页表 1 题注末句。
3. 查看 [checks.py](checks.py) 中同编号函数。数字来自表头下对应行、公式或报告列出的反例。除特别说明外，均分按等权复算，百分点直接相减，相对变化以基线作分母。保留一位小数通常先允许 ±0.05 的舍入，若结果差值可能来自未显示位数，就不能仅凭该差值判错。量化误差界、加权均值的限制和反例条件见各篇报告。
4. 脚本核对的是给定输入下的算术或有限例子。它不会从全文自动认定错误。请对读指标定义、表头、任务和版本。只有文字或图示冲突的报告会显示人工核对提示。165 的小型最小二乘复算逐对留出，先对每个样本的留出预测取平均，再算误差。u111 直接读取图 8 的矢量柱高。370 的概率比较以解析不等式为准，程序用有理数核末式。371 的概率界依赖报告中的解析极小点，少数样例仅作复算。

## 可选的上游核对

```sh
python fetch_sources.py 189 480
python fetch_sources.py --external 189 480
python fetch_sources.py --external 158 222
```

默认只下载指定编号的 PMLR 原件到内存并比对哈希。`--external` 改为核对 [upstream.csv](upstream.csv) 所列辅助材料。可加 `--save PATH` 保存到另一个目录。代码引用尽量固定为提交版本，检查脚本只比对字节、关键源文本或配置字段，不运行下载的程序。核验某次训练或出表实际用了哪一版仍需对应运行日志。变化中的网页、模型卡或未指定版本的预印本可能返回不同字节。网络失败或字节变化只说明需要重新核对来源。各报告的外部链接也可直接打开。

## Offline review

Work from the ICML-2026 directory. Open [index.html](index.html) for author, title and report text search. Read the [calculation output](verification.txt) or use the commands above. The first command block installs the pinned dependencies, checks the whole package and shows how to select reports. The reference environment uses Python 3.13 with assertions enabled. No model, GPU, dataset or third-party training program is needed.

1. Match the title and PMLR page range to the paper. Each report shows one author and corresponding institution from the first page. The number is the affiliation marker. Postal details may be shortened. Locators count physical PDF pages from 1, including appendices. Enter the page number manually if the viewer ignores links.
2. Every run checks the package hashes before checking the selected papers. For each included PDF the program checks file digest, length, authorship markers and normalized text digests of the cited pages. Normalization uses NFKD, keeps only alphanumeric characters, lowercases them and encodes as UTF-8. This checks version and location. Minus signs, column alignment and legend colors still require a visual check. The PDF for u65 is unchanged. Check only the last sentence of the Table 1 caption on p. 6.
3. Compare the input literals in the corresponding [calculation](checks.py) with the tables or definitions. Unweighted means, percentage-point differences and relative changes against the baseline are distinguished. A value reported to one decimal usually admits ±0.05 rounding. Read the specific assumptions and bounds in each report.
4. Arithmetic checks and finite examples cannot establish the interpretation on their own. Manual comparisons are marked as such. For 165, least squares uses leave-two-out predictions averaged per sample before computing errors. For u111, bar heights come from the vector fills in Figure 8. For 370, exact fractions check the final inequality of the analytical proof. For 371, the argument uses the analytical minimizer, with sample calculations as illustrations.

## Optional source check

The second command block checks original PDFs and then, with `--external`, supporting material from [upstream.csv](upstream.csv). Add `--save PATH` to retain verified bytes in a separate directory. The program checks hashes, selected source strings and configuration fields. It never runs downloaded code. A published commit does not identify the exact run behind a table. Live web pages, model cards and unversioned preprints may change. A network error or different bytes require fresh inspection of the source.
