# 核验说明 / How to verify a finding

在本目录运行下列命令。仅检查文件哈希可以直接使用 Python 3 标准库。复算需要 PyMuPDF，核验环境为 Python 3.13 和 requirements.txt 所列版本。安装依赖后可离线执行。单篇复算时把 ID 换成索引中的编号。

Run the commands from this directory. The hash check uses only the Python 3 standard library. For calculations, this edition was checked with Python 3.13 and the PyMuPDF version specified in requirements.txt. After installation the checks run offline. Replace ID with a report identifier for a single paper.

~~~shell
python verify.py --hashes
python -m pip install -r requirements.txt
python verify.py ID
python verify.py
python verify.py --images ID
~~~

## 核验范围

1. 先对照 sources.csv 的文件来源、标题、页数和 SHA-256。题录或在线 PDF 若有更新，应先确认是否与本次保存的版本相同。作者顺序取自题录。署名一律以所附原文中的姓名、上标和机构为准。
2. 从 PDF 第一页开始计页，按每份报告给出的表号、图号或公式定位。manifest.json 记录截图坐标和缩放倍率。可选的 --images 会在本机重新截取该区域并逐像素比较。系统字体或渲染库变化可能使像素不同。
3. checks 目录每篇一份脚本。部分脚本从 PDF 中直接提取数字，部分将人工对照的表格值或公式写入脚本。后者应配合稿件原页核对输入值。脚本完成说明所列断言成立。原文如何解释以及结论需要改到什么程度，仍须阅读上下文。
4. 涉及比较时先统一模型、配置、样本、指标方向和单位。一般允许每个显示值存在末位半个单位的舍入误差。若结论依赖权重或其他前提，报告会明确条件。没有公布的数据不能据此补造。
5. 本批核对已发表内容，未训练或测试论文模型。核验代码为本次复核所写。原论文的版权及许可仍归相应权利人。本仓库未为第三方原文另行授权。

## Scope

1. Check the source, title, page count and SHA-256 in sources.csv. Compare versions first if the online copy has changed. The author list follows bibliographic metadata. The byline and affiliation markers in the archived PDF determine inclusion.
2. Start at the first PDF page and use each report’s table, figure or equation locator. The manifest records crop coordinates and scale. The optional --images switch renders the same regions and compares pixels. Different fonts or rendering libraries can change the output.
3. Each paper has its own script in checks. Some scripts extract numbers directly. Others use transcribed cells or equations. Check transcriptions against the pages supplied. A successful run verifies the stated assertions. Read the original context to assess the interpretation and scope.
4. Align models, settings, samples, metric directions and units before comparing. The usual rounding allowance is half a unit in the last displayed digit. Reports identify assumptions about weights or other conditions. Unpublished data remain unknown.
5. These checks concern published material. We did not train or test the models. The scripts were written for this review. The rights and licenses covering the original papers remain with their respective holders. This repository grants no additional rights over third-party material.
