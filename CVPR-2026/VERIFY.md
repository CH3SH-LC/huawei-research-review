# CVPR 2026 · 复核范围与复算

[中文索引](README.md) · [English](#english) · [离线阅读器](index.html) · [来源清单](sources.csv) · [逐图位置](manifest.json)

## 怎样核对一项结论

下载整个目录后，直接打开 `index.html` 可按编号、论文名、问题标题、署名示例或 DOI 检索。页面只加载本地资源。由 GitHub 在线浏览时，使用中英文 Markdown 索引。所有 C 编号只是本目录的编号，缺号通常表示未达到收录标准。

1. 以 [C027](reports/C027.md) 为例，先读第 7 页两张表和第 8 页的文字。页码按随附 PDF 计，从 1 起。页内链接在部分预览器中会失效，可下载后手动翻页。
2. 从同一行抄录四个分项和 Avg，比较等权结果。再运行 `python recalculate.py C027`。脚本还会检验是否存在各行通用的非负权重。输出以百分之一分为单位，最小残差 248，舍入至多解释 10。这个检验不能排除分行权重或不同样本分母。
3. 对各报告，先核对原图及表注，再核对代码输入。C042 的 108 项输入在[独立表格](worksheets/C042.csv)内，脚本会逐项打印与舍入区间不相交的结果。纯引文、编号等条目由所列原页直接对照，不附算术函数。

## 离线运行

在本目录使用 Python 3.10 或更新版。以下两条只用标准库。脚本不联网。

```sh
python -B verify.py
python -B recalculate.py
```

如需按像素比较 PDF 原页与摘图，另行安装与生成时相同版本的 PyMuPDF，再运行可选的图像检查。不同渲染器、操作系统或字体版本可能引起像素差异。

```sh
python -m pip install -r requirements.txt
python -B verify.py --images
```

[核验程序](verify.py)核对清单、SHA-256、报告、相对链接、阅读器目录、摘图引用和署名字段。默认模式核对页码是否落在登记页数内，图像模式还打开 PDF 重查页数，按原页左上角为原点的点坐标和 2.5 倍比例重绘摘图，不显示批注。[复算程序](recalculate.py)检验已录入的输入和报告给出的数值关系。两者都不替代原始数据和独立实验。散列值只用于识别本批文件，不能证明发布者身份。

## 取舍依据

**覆盖范围**　已核对登记的 75 条主会记录，包含 55 份旧报告线索。这一批按原文、署名和独立复算重新取舍，未把旧报告视为已确认结论。未据此估算全会问题比例。

**署名**　以论文首页明列的 Huawei 为准。单独出现资助、实习、邮箱或其他公司名称均不够。各 `metadata/Cxxx.json` 节选 IEEE 向 Crossref 提交的 DOI、标题、会议信息、出版时间及有关作者字段，不是完整作者名单。C012 的原页漏配编号，须与作者字段合读。C073、C075 的原页单位 3 明列 Huawei，元数据把 Huawei 存在 `affiliation.place`。

**版本**　每条有 CVF 题录与原文地址、DOI、Crossref API 及下载镜像的固定版本链接。论文为带 CVF 水印的公开版 PDF，保留镜像原文件。核对了标题、作者和署名，没有对 CVF 官网或 IEEE Xplore 逐字节比对。C044 的镜像题录与文件首页拼写不一致，详见报告。报告另引用作者稿、指标原文或评测源码时均单列链接，不能把不同版本的数字直接当成同一批实验。

**判断**　先对齐任务、分组、指标方向和单位，再查图、表、正文是否相符。按通常的四舍五入给每项保留末位的一半误差。核对百分点与相对百分比时保留分母。权重、轮次或样本范围不详时只报告能确认的展示差异，不能由此断定某个运行结果错误。分级反映已证实问题的影响范围，不评价作者或机构。未列入不表示论文其余部分均正确。

<a id="english"></a>

## Scope and verification

[English index](index.en.md) · [Local reader](index.html#en) · [Sources](sources.csv) · [Excerpt coordinates](manifest.json)

Open `index.html` from a downloaded copy to search by ID, title, finding, example author or DOI. It loads local resources only. On GitHub, use the Markdown indices. IDs are internal. Count pages from 1 in the enclosed PDF. Download it if a preview ignores the page fragment.

For [C027](reports/C027.md#english), read the two tables on p. 7 and the discussion on p. 8. Check the four inputs and Avg in each row, then run `python recalculate.py C027`. The shared-weight test reports residuals in hundredths. The minimum is 248 and the rounding bound is 10. The test does not exclude row-specific weights or denominators. For C042 the [worksheet](worksheets/C042.csv) lists 108 inputs. The script prints entries whose rounding intervals do not intersect. Check citations and labels directly on the included pages.

With Python 3.10 or later, run `python -B verify.py` and `python -B recalculate.py` in this directory. Both work offline with the standard library. The first checks SHA-256, manifests, local links, reader entries, affiliation fields and page references against registered page counts. The second repeats calculations on transcribed values. Neither reruns experiments or verifies underlying data. Check the transcriptions against the original tables. Hashes identify this copy without authenticating the publisher.

Optionally install the [pinned renderer](requirements.txt) with `python -m pip install -r requirements.txt`, then run `python -B verify.py --images` to open the PDFs, recount pages and compare pixels. Excerpt rectangles use PDF points from the top left, scaled by 2.5, with annotations hidden. Renderer or platform differences can affect pixels.

**Coverage**　We reviewed 75 registered main-conference records, including 55 earlier leads. Each was reconsidered against source text, affiliations and fresh calculations. No conference-wide rate is inferred.

**Affiliations**　The title page must explicitly name Huawei as an affiliation. Funding, internships, email addresses or another company name alone do not qualify. Files under `metadata/` retain selected bibliographic and author fields from the IEEE deposits at Crossref. They omit unrelated authors. For C012 read the title page together with the explicit author record. For C073 and C075, affiliation 3 names Huawei and Crossref puts it in `affiliation.place`.

**Versions**　Each report links to CVF, the DOI, Crossref and a fixed mirror. The enclosed CVF-watermarked open-access PDFs preserve the archived bytes. We compared titles, authors and affiliations. We could not compare bytes with the CVF or IEEE Xplore hosts. See C044 for spelling differences between the catalog and title page. Author manuscripts, metric definitions and evaluation code are identified separately.

**Decisions**　Match tasks, groups, metric directions and units. Allow half a unit in the last displayed place for ordinary rounding. Distinguish point differences from relative changes. Where weights, runs or subsets are uncertain, the report addresses only the documented discrepancy. A tier describes the effect of the specific finding. The review makes no inference about intent, misconduct or the correctness of unlisted material.
