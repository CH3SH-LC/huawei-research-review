# ElasticDiT · The four-domain mean for SD-3.5-medium

**Tier II · Link only**　[中文](README.md) · [Verification script](check.py) · [Author version 2605.15684v1](https://arxiv.org/abs/2605.15684v1) · [Page containing Table 1](https://arxiv.org/pdf/2605.15684v1#page=9)

*ElasticDiT: Efficient Diffusion Transformers via Elastic Architecture and Sparse Attention for High-Resolution Image Generation on Mobile Devices*  
Kunpeng Du, Haizhen Xie, Sen Lu, Lei Yu, Binglei Bao, Huaao Tang, Chuntao Liu, Hao Wu, Yang Zhao, Zhicai Huang, Heyuan Gao, Zhijun Tu, Jie Hu, Xinghao Chen

Page 1 links corresponding authors Jie Hu and Xinghao Chen to Huawei Technologies by a double dagger. This public technical report dated 15 May 2026 carries a restricted distribution notice. This directory contains public links, the numbers needed for verification and a script. The paper is omitted.

## Reading the table

The left side of Table 1 on page 9 gives HPSv2.1 scores in four visual domains and their average. Reading Photo, Animation, Concept and Paint for SD-3.5-medium gives

```text
(29.11 + 33.39 + 32.40 + 32.11) / 4 = 31.7525
```

The printed mean is **31.57**, a difference of 0.1825. Allowing 0.005 rounding on each component gives a lower bound of 31.7475, still above the printed mean plus 0.005.

The comparison with PixArt reverses. The printed averages put 31.57 below PixArt’s 31.65. Equal weighting gives 31.7525 and 31.6475 respectively, a lead of 0.105 for SD-3.5-medium. The ElasticDiT row remains ahead of both.

## Could a common set of unequal weights explain this?

Suppose all rows use the same four nonnegative weights summing to one. For each row calculate 100 × (component − printed mean) for each of the four domains. After allowing for rounding on both sides, each row’s weighted difference must fall between −1 and 1.

Take the first four rows of Table 1 in order and combine these differences column by column with coefficients 118, −151, 54 and −14. The results are 1074, 958, 958 and 985. Any weighted mean of these is at least 958. Yet the row error bounds permit at most 118+151+54+14=337. No common nonnegative weighting reconciles the entries.

This check concerns the stated table in this version. Different weights by model or undisclosed evaluation subsets would require clarification. The table does not establish which entry to correct. No model was run.

## Offline verification

Run `python check.py` with Python 3 and its standard library. The script uses numbers transcribed from Table 1. Optionally run `python check.py paper.pdf` with a local copy to check its SHA-256 as well. The script makes no network requests.

The reviewed file has SHA-256 `67a0bb9b0c5579e2a5dcd92bb82bcaa4e53984955fd271b8a54fab2173c70175`.
