# 核验与复算 / Verification and reproduction

[中文索引](README.md) · [English index](index.en.md) · [verify.py](verify.py) · [运行记录 / Log](verification.txt) · [上游文件 / Upstream material](upstream/README.md)

## 核验 90 份原文和报告

下载仓库并进入 `ICLR-2026` 目录。使用 Python 3.10 或更高版本，建议在独立的虚拟环境中安装依赖。运行时请保留断言，勿使用 `-O`。依赖装好后，原件校验和复算均可离线完成。

## Verify the 90 papers and reports

Download the repository and enter `ICLR-2026`. Use Python 3.10 or newer, preferably in a virtual environment. Keep assertions enabled and avoid `-O`. Once dependencies are installed, verification and calculations run offline.

```sh
python -m pip install -r requirements.txt
python verify.py
```

- 核对 90 个 PDF 的 SHA-256、页数、论文集链接和清单，检查中英文分册、网页报告、Markdown 报告、188 张截图和 35 张 CSV 复算表。35 张表共 1,030 行数据。部分数字从 PDF 重新提取，部分取自逐项录入的工作表。后者只重做计算，录入值仍需与原页对照。
- The verifier checks the hashes, page counts and source mappings for all 90 PDFs. It checks the two volumes, web and Markdown reports, 188 excerpts and 35 CSV worksheets with 1,030 data rows. Some checks extract values directly from PDFs. Others recompute from manually transcribed inputs, which readers should check against the cited pages.
- 页首关键词只用于筛查文件是否错配。署名依据、论断的范围和反例能否成立，请看逐篇的“如何核验”和“结论边界”。检验通过不意味着重训了论文模型，也不能认定问题的原因。
- The first-page keyword check only guards against file mix-ups. The reports explain author affiliations, assumptions, findings and limits. Passing the checks does not reproduce full training or identify the cause of a discrepancy.

## 两项可选实验 / Two optional experiments

在安装了 PyTorch 的环境里运行下方命令。此次记录使用 Python 3.13.13、PyMuPDF 1.27.2.3 和 PyTorch 2.15.0 CPU 版。其他提取器版本可能改变字符次序。  
Run the following with PyTorch installed. The recorded run used Python 3.13.13, PyMuPDF 1.27.2.3 and PyTorch 2.15.0 on CPU. Other PDF extractor versions may change the text order.

```sh
python verify.py --torch-check --relay
```

- [118 · MOSS](reports/118.md)　`--torch-check` 用双精度 AdamW 对照 100 步的十进制递推。这是一维反例，无法据此得知原训练中是否发生溢出。  
  Double-precision AdamW checks the 100-step decimal recurrence. This is a scalar counterexample. It does not establish overflow in the published training runs.
- [114 · RelayFormer](reports/114.md)　`--relay` 先核对[固定版本文件](upstream/114/models/RelayFormer.py)的 SHA-256，只取第 217–235 行的切块函数。合成输入仅更改一帧，检查输出块跟随变化的数量。  
  After verifying the pinned source hash, the script runs only the patch function on lines 217–235. It changes one frame of a synthetic input and counts the affected output patches.

## 文件与范围 / Files and scope

`python verify.py --package-only` 跳过原论文与实验，仅核对报告包。`--pdf-dir` 可指定单独存放的原件目录，按编号命名，例如 `118.pdf`。  
`python verify.py --package-only` skips the original paper PDFs and experiments. Use `--pdf-dir` for a separate paper directory with names such as `118.pdf`.

[哈希清单](SHA256SUMS.txt) 记录本目录交付文件的 SHA-256，清单自身除外。[题录](sources.csv) 提供原始 PDF 链接、作者、来源和取回时间。若只想核实某一篇，可对照编号、报告中的定位、截图与 PDF 原页，再按报告中的方法重算。  
The [checksum list](SHA256SUMS.txt) covers the distributed files in this directory except itself. The [source table](sources.csv) records authors, official URLs and retrieval times. For a single finding, compare the excerpts with the cited pages of the original and follow the report’s method.

[上游代码清单](upstream/README.md) 提供版本、许可证和文件哈希。选读 250 与 358 号涉及的上游文件时，可另用 `fetch_sources.py` 下载。主核验脚本无需联网，也不需要这些下载。  
The [upstream inventory](upstream/README.md) records revisions, licenses and hashes. The five optional files for 250 and 358 are available through `fetch_sources.py`. The main verifier runs without network access or those downloads.

## 按论文查复算函数 / Checks by review ID

以下 34 篇另有针对论文内容的计算或原文断言，函数只覆盖其中列出的检验。其余 56 篇按报告说明对照图表、原句、公式或引文。文件完整性检查覆盖全部 90 篇。  
The following 34 reviews have additional calculations or source-text assertions in the script. Each function tests only the assertions it implements. The other 56 findings require following the written comparisons of figures, passages, formulas or references. File verification covers all 90.

| 报告 / Review | 函数 / Functions | 复算表 / Worksheets |
|---|---|---|
| [118](reports/118.md) | `moss()` · `supplements()` | [adam-100.csv](evidence/118/adam-100.csv) · [adam-settings.csv](evidence/118/adam-settings.csv) · [GEMM.csv](evidence/118/GEMM.csv) · [SNR.csv](evidence/118/SNR.csv) |
| [272](reports/272.md) | `circuits()` | [circuits.csv](evidence/272/circuits.csv) |
| [358](reports/358.md) | `signals()` | [comparison.csv](evidence/358/comparison.csv) |
| [484](reports/484.md) | `longbench()` | [longbench.csv](evidence/484/longbench.csv) · [weights.csv](evidence/484/weights.csv) |
| [96](reports/96.md) | `supplements()` | [latency.csv](evidence/96/latency.csv) |
| [97](reports/97.md) | `pusa()` | [vbench.csv](evidence/97/vbench.csv) |
| [103](reports/103.md) | `supplements()` | [accuracy.csv](evidence/103/accuracy.csv) |
| [104](reports/104.md) | `supplements()` | [ablation.csv](evidence/104/ablation.csv) |
| [106](reports/106.md) | `supplements()` | [gaps.csv](evidence/106/gaps.csv) |
| [112](reports/112.md) | `supplements()` | [LongBench.csv](evidence/112/LongBench.csv) |
| [114](reports/114.md) | `numbers()` · `relay()` | — |
| [116](reports/116.md) | `supplements()` | [fine.csv](evidence/116/fine.csv) · [transfer.csv](evidence/116/transfer.csv) |
| [117](reports/117.md) | `supplements()` | [time-cost.csv](evidence/117/time-cost.csv) |
| [119](reports/119.md) | `weights()` | — |
| [122](reports/122.md) | `supplements()` | [retention.csv](evidence/122/retention.csv) |
| [126](reports/126.md) | `supplements()` | [harmonic.csv](evidence/126/harmonic.csv) · [std.csv](evidence/126/std.csv) |
| [128](reports/128.md) | `supplements()` | [counts.csv](evidence/128/counts.csv) |
| [133](reports/133.md) | `numbers()` | — |
| [155](reports/155.md) | `supplements()` | [table-3.csv](evidence/155/table-3.csv) |
| [169](reports/169.md) | `supplements()` | [table-1.csv](evidence/169/table-1.csv) |
| [250](reports/250.md) | `supplements()` | [f1.csv](evidence/250/f1.csv) |
| [261](reports/261.md) | `numbers()` | [table10.csv](evidence/261/table10.csv) |
| [268](reports/268.md) | `supplements()` | [fig5.csv](evidence/268/fig5.csv) |
| [279](reports/279.md) | `supplements()` | [counts.csv](evidence/279/counts.csv) · [gate.csv](evidence/279/gate.csv) |
| [305](reports/305.md) | `supplements()` | [users.csv](evidence/305/users.csv) |
| [316](reports/316.md) | `supplements()` | [weights.csv](evidence/316/weights.csv) |
| [318](reports/318.md) | `supplements()` | [certificate.csv](evidence/318/certificate.csv) · [ratios.csv](evidence/318/ratios.csv) |
| [373](reports/373.md) | `weights()` | [models.csv](evidence/373/models.csv) |
| [396](reports/396.md) | `cubes()` | [cubes.csv](evidence/396/cubes.csv) |
| [452](reports/452.md) | `optmerge()` | — |
| [485](reports/485.md) | `numbers()` | — |
| [486](reports/486.md) | `numbers()` | — |
| [1529](reports/1529.md) | `insertions()` | [insertion.csv](evidence/1529/insertion.csv) |
| [360](reports/360.md) | `numbers()` | — |
