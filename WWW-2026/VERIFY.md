# 核验方法与边界 / Verification

只收录原件署名栏列有华为单位且能定位到具体问题的版本。首页含出版 DOI 只能确认文稿对应的出版记录，不能证明作者公开稿与出版平台当前文件逐字一致。对预印本的判断不外推至出版版。页码从 PDF 第 1 页算起。先比对原文、图例、单位和统计范围，再检查脚本输入。证据截图只辅助定位，以完整原件为准。

一级涉及核心方法或主要结论。二级影响局部结果或解释。三级为引文、标签或排印问题。每篇按最高等级计一次。本文不推断个人责任、动机或研究不端，样本不用于估算全会问题比例。

使用 Python 3.10 或更高版本及 PyMuPDF，在本目录运行 `python -B verify.py --verbose` 核对清单、页数、署名机构关键词、文内链接及核算脚本。脚本只检查所列公式、数字或文本，图中读数仍须目视核对。未运行论文代码、训练或测试模型。

Only copies with an explicit Huawei affiliation in the byline and a verifiable issue are listed. A DOI printed on an author copy identifies its publication record. The publisher’s current file may differ. Findings on preprints apply only to the enclosed versions. PDF page numbering starts at 1. Check the source passages, chart legends, units, populations and script inputs against the complete file.

Tier 1 concerns a central method or main conclusion. Tier 2 concerns a local result or interpretation. Tier 3 covers references, labels or typesetting. Each paper appears once at its highest tier. These findings do not establish individual responsibility, intent, misconduct or prevalence across the venue.

With Python 3.10 or later and PyMuPDF, run `python -B verify.py --verbose` here to check the manifest, page counts, affiliation keyword, local links and scripts. The scripts check the specified formulas, values or text. Chart readings require visual inspection. No author code or model training or evaluation was run.
