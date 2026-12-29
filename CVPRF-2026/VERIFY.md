# CVPR Findings 2026 · 核验范围和方法

[中文索引](README.md) · [English](#english) · [复算程序](recalculate.py) · [逐图坐标](manifest.json)

2026 年 12 月 29 日核验。先核对 21 条登记项与 [IEEE Findings 论文集](https://doi.org/10.1109/CVPRF71909.2026.00004)的 DOI 记录，另按论文集名称筛查 Crossref 返回的 946 条题录，其中包含前置材料。20 条已登记项在作者单位中含 Huawei，另 1 条只见 Futurewei。仅有资助、邮箱或任职线索不足以收录。20 条中取得 14 篇相应版本，1 篇的作者稿首页未明署 Huawei，另 6 篇尚缺可核全文。没有将缺件视为无问题。未据此估计论文集问题率。

- **论文集版**　[F013](reports/F013.md) 以伦敦大学学院保存的论文集 PDF 为准，采用 PDF 的 1 至 11 页，对应印刷页码 9444 至 9454。第 12 页的证明另取自 [arXiv v3](papers/F013-proof.pdf#page=12)。两文件合计仍是同一篇。一级针对严格保证需要增加条件，不能由此否定实验中的平均改善。
- **作者稿**　其余四篇只在固定版本的 arXiv 文稿上核验。以题名、作者和署名核对 DOI 对应关系。二级影响局部数值或叙述，三级只影响表号。这四篇不计入已确认的正式版问题。每份报告均给出首页单位、原件链接和 SHA-256。署名 JSON 仅节选出版方提交到 Crossref 的题录和相关作者字段。
- **核验方式**　进入本目录，在 Python 3.10 或更新版本中先后运行以下两条离线命令。第一条核对文件指纹、报告、来源、署名字段、摘图引用和本地链接。第二条复核 F013 的有限例子及三个作者稿的算术。F006 为交叉引用，可直接对照第 3、4 和 12 页。

```sh
python -B verify.py
python -B recalculate.py
```

[F003 工作表](worksheets/F003.csv)每行先列第 6 页表 1 的汇总值，再列第 14 页表 6 的 20 项。D01 至 D20 对应表 6 自上而下四组，每组按从左到右的顺序。脚本对 30 个汇总值逐一比较，允许分项和总值各 0.05 的舍入误差。输入仍需与原页核对。若要按像素核对截图，先运行 `python -m pip install -r requirements.txt`，再用 `python -B verify.py --images`。摘图坐标从原页左上角起算，按 2 倍渲染，不含批注。不同系统的字体和渲染器可能引入像素差异。这些检查不重跑实验。

<a id="english"></a>

## Scope and verification

[English index](index.en.md) · [Sources](sources.csv) · [File hashes](SHA256SUMS.txt)

Reviewed 29 December 2026. We checked 21 previously listed records and screened 946 Crossref entries for the Findings proceedings, including front matter. Of the 21, twenty name Huawei in author records and one names only Futurewei. We located versions of fourteen of the twenty. One manuscript lacked an explicit Huawei byline. Six full texts remained unavailable. Missing material does not count as evidence of correctness, and this is not a prevalence estimate.

**Proceedings paper.** [F013](reports/F013.md#english) uses the University College London copy, PDF pages 1–11, printed pages 9444–9454. The proof is on p. 12 of the separate [arXiv v3 manuscript](papers/F013-proof.pdf#page=12). Both files refer to one paper. Tier I concerns the strict guarantees, leaving the observed average improvement intact.

**Author manuscripts.** Four reports apply only to the identified arXiv versions. Title, authors and affiliations were checked against the associated DOI records. Tier II concerns local comparisons and Tier III a table reference. These four are excluded from the confirmed proceedings count. Metadata files contain selected bibliographic and author fields from IEEE deposits at Crossref.

**Reproduction.** Run `python -B verify.py` and `python -B recalculate.py` in this directory with Python 3.10 or later. These offline checks cover file hashes, local links, source records, reports, example affiliations, the finite example in F013 and three manuscript calculations. Compare the F006 cross-reference directly on pp. 3, 4 and 12.

In the [F003 worksheet](worksheets/F003.csv), Table1 records the aggregate on p. 6. D01–D20 follow Table 6 on p. 14 in four blocks from top to bottom, each read from left to right. All 30 means are checked with 0.05 allowed for rounded inputs and 0.05 for each reported aggregate. Compare the transcribed inputs against the paper. To compare pixels, install with `python -m pip install -r requirements.txt` and run `python -B verify.py --images`. Excerpts use top-left page coordinates at scale 2 with annotations hidden. Platform differences may change pixels. These checks do not rerun experiments.
