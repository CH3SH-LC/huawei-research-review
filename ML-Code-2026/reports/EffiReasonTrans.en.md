[Index](../index.en.md) · [中文](EffiReasonTrans.zh.md) · Tier 2

# A slightly shorter output earns credit in Algorithm 2 but always receives zero in the released function

**EffiReasonTrans: RL-Optimized Reasoning for Code Translation**

Yanlin Wang, Rongyi Ou, Yanli Wang, Mingwei Liu, Jiachi Chen, Ensheng Shi, Xilin Liu, Yuchi Ma, Zibin Zheng

[IEEE TSE 52(8), 2026 · author manuscript](https://doi.org/10.1109/tse.2026.3693795) · [Full text](../papers/EffiReasonTrans.pdf) · [Source PDF](https://mingwei-liu.github.io/assets/pdf/TSE2026CodeTrans.pdf) · [Python](../checks/EffiReasonTrans.py)

[Registration](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/rl_grpo.py#L180-L202) · [Reward](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/rewards.py#L29-L53) · [Template](https://github.com/DeepSoftwareAnalytics/EffiReasonTrans/blob/b9fedd344aacbb6e39a5229076a04e5581f939eb/training_scripts/grpo_config_files/config_template.yaml#L39-L44) · [Offline excerpts](../sources/EffiReasonTrans.json)

## Affiliation and source

The author-hosted copy lists Ensheng Shi, Xilin Liu and Yuchi Ma at Huawei Cloud Computing Technologies Co., Ltd. The LaTeX template header remains in this file. The journal typesetting has not been checked. Code references use commit b9fedd344aacbb6e39a5229076a04e5581f939eb.

## Where to look

Compare Algorithm 2 and the length-reward definition on page 5 with rewards.py lines 29–53, rl_grpo.py lines 180–202 and the configuration template lines 39–44. Also see the RQ3 summary on page 8 and the rightmost panel of Figure 5 on page 9.

## Calculation

To isolate the rule from the units, give both versions a reference length of 100, output length 95, tolerance 0.1 and cap 1024. Algorithm 2 uses the absolute difference and gives 1−5/10=0.5. The function returns zero whenever the output is shorter than the reference. Both give 0.5 for length 105. The manuscript also defines reference length as the combined token count for the reasoning and translated code. The script puts reasoning in the prompt, passes answer as solution and applies len without an explicit combined token count.

## Implications and limits

The reward changes for shorter outputs. Separately, dividing blue by green latency bar heights from the common zero in Figure 5 gives about 0.80 for Java to Python and 1.43 for C++ to Java. The latter is the largest of six ratios. The plotted latencies do not support the summary’s 3.2-fold speedup. Vector bar heights are approximate graphical evidence. No training script was executed and the revision used in the experiments is unknown.

## Page excerpts

[p. 1](../papers/EffiReasonTrans.pdf#page=1)

![p. 1](../evidence/EffiReasonTrans-1-p1.png)

[p. 5](../papers/EffiReasonTrans.pdf#page=5)

![p. 5](../evidence/EffiReasonTrans-2-p5.png)

[p. 5](../papers/EffiReasonTrans.pdf#page=5)

![p. 5](../evidence/EffiReasonTrans-3-p5.png)

[p. 8](../papers/EffiReasonTrans.pdf#page=8)

![p. 8](../evidence/EffiReasonTrans-4-p8.png)

[p. 9](../papers/EffiReasonTrans.pdf#page=9)

![p. 9](../evidence/EffiReasonTrans-5-p9.png)

SHA-256 · `e2c0644944b1e5e54ce1ffd165694eb9ad8a2e2e7980251fcb7c08ac89970dc2`
