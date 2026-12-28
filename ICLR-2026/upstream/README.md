# 核对用上游代码 / Upstream evidence

[复核索引 / Index](../README.md) · [文件指纹 / File digests](files.json) · [复算说明 / Run the checks](../VERIFY.md)

这里只收录个案核对时引用的源文件与说明。完整实现和运行环境请查阅所列上游项目。文档快照以 `.txt` 结尾，内容未改。各项目的许可只适用于相应上游材料。

This folder records the source files and documentation cited in individual reviews. Consult the upstream repositories for complete implementations and environments. Archived documentation has a `.txt` suffix and unchanged bytes. Each upstream license applies to its own material.

在第 250 和 358 号所用的版本中未找到许可文件。若要核对这五份源码，可在 `ICLR-2026` 目录运行下方命令。脚本只下载、校验并保存，不执行这些文件。

We found no license file in the revisions consulted for reviews 250 and 358. To inspect those five files, run the command below from `ICLR-2026`. It downloads, verifies and saves the files without running them.

```sh
python fetch_sources.py ../../source-check
```

<a id="review-97"></a>

## 97 · Vchitect/VBench

[报告 / Review](../reports/97.md) · [上游版本 / Commit](https://github.com/Vchitect/VBench/tree/fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490) · `fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490`

[Apache-2.0](97/LICENSE)

| 源文件 / Source | 存档 / Snapshot | SHA-256 |
|---|---|---|
| [scripts/cal_i2v_final_score.py](https://github.com/Vchitect/VBench/blob/fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490/scripts/cal_i2v_final_score.py) | [查看 / View](97/scripts/cal_i2v_final_score.py) | `fd9e92b5d1bb3eb3413516e26c48f3e923516a70c2c9ecf1b17598fc94f7770e` |
| [scripts/constant.py](https://github.com/Vchitect/VBench/blob/fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490/scripts/constant.py) | [查看 / View](97/scripts/constant.py) | `c265be4cb51f95257e0b9dfbcb95453d39edca47ee14cb3f7b11e6f20f165e17` |
| [vbench2_beta_i2v/README.md](https://github.com/Vchitect/VBench/blob/fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490/vbench2_beta_i2v/README.md) | [查看 / View](97/vbench2_beta_i2v/README.md.txt) | `5e54d6e3bc67057848416e1e7fd0f20cd13d4c67cc74e10de78047cf6431d895` |
| [LICENSE](https://github.com/Vchitect/VBench/blob/fd18b3d055cb0fc6f066ca90fe2c3c8cbb698490/LICENSE) | [查看 / View](97/LICENSE) | `43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1` |

<a id="review-114"></a>

## 114 · WenOOI/RelayFormer

[报告 / Review](../reports/114.md) · [上游版本 / Commit](https://github.com/WenOOI/RelayFormer/tree/23c973fc956195537d85148d124d6a146243f6c9) · `23c973fc956195537d85148d124d6a146243f6c9`

[MIT](114/LICENSE)

| 源文件 / Source | 存档 / Snapshot | SHA-256 |
|---|---|---|
| [datasets/hybrid_dataset.py](https://github.com/WenOOI/RelayFormer/blob/23c973fc956195537d85148d124d6a146243f6c9/datasets/hybrid_dataset.py) | [查看 / View](114/datasets/hybrid_dataset.py) | `f7c9622d54ddabb3b254f741bc3f2de7ce95b4235f8049c752197ac73c0fadb6` |
| [models/RelayFormer.py](https://github.com/WenOOI/RelayFormer/blob/23c973fc956195537d85148d124d6a146243f6c9/models/RelayFormer.py) | [查看 / View](114/models/RelayFormer.py) | `c6dabe3c2ca692b8bce85090a668d2e2c8a75b154c02500b333965f51d418abc` |
| [LICENSE](https://github.com/WenOOI/RelayFormer/blob/23c973fc956195537d85148d124d6a146243f6c9/LICENSE) | [查看 / View](114/LICENSE) | `49b8601bc931cb5cff60edc3204b342519dc6436d7f3d1aeb13da594006aa97a` |

<a id="review-128"></a>

## 128 · MIRALab-USTC/CGPO

[报告 / Review](../reports/128.md) · [上游版本 / Commit](https://github.com/MIRALab-USTC/CGPO/tree/49967f7df4426e8afa2eea23ff8c29acab7c731a) · `49967f7df4426e8afa2eea23ff8c29acab7c731a`

[Apache-2.0](128/LICENSE)

| 源文件 / Source | 存档 / Snapshot | SHA-256 |
|---|---|---|
| [README.md](https://github.com/MIRALab-USTC/CGPO/blob/49967f7df4426e8afa2eea23ff8c29acab7c731a/README.md) | [查看 / View](128/README.md.txt) | `dbb1b3490ee8f4e1f193841611d7ce12b0d12cca235867413c773813c0c4e7a3` |
| [evaluation/eval_supergpqa.py](https://github.com/MIRALab-USTC/CGPO/blob/49967f7df4426e8afa2eea23ff8c29acab7c731a/evaluation/eval_supergpqa.py) | [查看 / View](128/evaluation/eval_supergpqa.py) | `789f839a524d1f5e4aa7f9d67a277b9e74899d9237848f52993a4ed2f3df4385` |
| [LICENSE](https://github.com/MIRALab-USTC/CGPO/blob/49967f7df4426e8afa2eea23ff8c29acab7c731a/LICENSE) | [查看 / View](128/LICENSE) | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |

<a id="review-250"></a>

## 250 · NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD

[报告 / Review](../reports/250.md) · [上游版本 / Commit](https://github.com/NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD/tree/e874e30f1c74350e283c7c80e46b3fe6b9ccda6e) · `e874e30f1c74350e283c7c80e46b3fe6b9ccda6e`

未找到许可文件，保留链接和指纹。  
No license file found. Links and hashes are provided.

| 源文件 / Source | 存档 / Snapshot | SHA-256 |
|---|---|---|
| [CS-LSTMs/get_f1_score.py](https://github.com/NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD/blob/e874e30f1c74350e283c7c80e46b3fe6b9ccda6e/CS-LSTMs/get_f1_score.py) | [按需取回 / Fetch](../fetch_sources.py) | `64272b08e3b9064772605c0e816c96dd6fbf1da098a518bbab37c5a436e87741` |
| [CS-LSTMs/model.py](https://github.com/NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD/blob/e874e30f1c74350e283c7c80e46b3fe6b9ccda6e/CS-LSTMs/model.py) | [按需取回 / Fetch](../fetch_sources.py) | `3107eff54024cd37a6b696bbcc1ed231813808c525f1b8f2d06185a602b8aea0` |
| [CS-LSTMs/run_all.sh](https://github.com/NESA-Lab/Contextual-and-Seasonal-LSTMs-for-TSAD/blob/e874e30f1c74350e283c7c80e46b3fe6b9ccda6e/CS-LSTMs/run_all.sh) | [按需取回 / Fetch](../fetch_sources.py) | `c434480ad871e7e453e032dc0c4e35daba4493a242d4b9a9d2db1cf9dfb030e8` |

<a id="review-358"></a>

## 358 · xywen97/ReasoningScaffolding

[报告 / Review](../reports/358.md) · [上游版本 / Commit](https://github.com/xywen97/ReasoningScaffolding/tree/d9f08d69d76b6540db6fffedeedf238cd72c09b7) · `d9f08d69d76b6540db6fffedeedf238cd72c09b7`

未找到许可文件，保留链接和指纹。  
No license file found. Links and hashes are provided.

| 源文件 / Source | 存档 / Snapshot | SHA-256 |
|---|---|---|
| [combined_reasoning.py](https://github.com/xywen97/ReasoningScaffolding/blob/d9f08d69d76b6540db6fffedeedf238cd72c09b7/combined_reasoning.py) | [按需取回 / Fetch](../fetch_sources.py) | `f26101e35bcf96b0fbccd7e6c25e268b905316bf5f2cb4c4dfba53be6a143b3b` |
| [eval_signalcontrol.py](https://github.com/xywen97/ReasoningScaffolding/blob/d9f08d69d76b6540db6fffedeedf238cd72c09b7/eval_signalcontrol.py) | [按需取回 / Fetch](../fetch_sources.py) | `f4a73aa95740632958ccd8cad10a2aa53af0faafdbb6b12986e675670a50b07f` |
