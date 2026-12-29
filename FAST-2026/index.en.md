# FAST 2026 paper review

[中文](README.md) · [Publication listing](https://www.usenix.org/conference/fast26/technical-sessions) · [Verification](VERIFY.md)

The reviews use the USENIX proceedings PDFs, counting the cover as page 1. Five papers cover build time, a figure caption and selection rule, a latency breakdown, checkpoint overhead and a bandwidth calculation.

## Tier 2 · Towards Condensed and Efficient Read-Only File System via Sort-Enhanced Compression

[All six total image build time reductions fall below the stated lower bound](reports/RubikFS.en.md)

[PDF](papers/RubikFS.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/huang) · [Python](checks/RubikFS.py)

## Tier 2 · CacheSlide: Unlocking Cross Position-Aware KV Cache Reuse for Accelerating LLM Serving

[Figure 10 reverses the time-to-first-token comparison with PromptCache](reports/CacheSlide.en.md)

[PDF](papers/CacheSlide.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/liu-yang) · [Python](checks/CacheSlide.py)

## Tier 2 · RosenBridge: A Framework for Enabling Express I/O Paths Across the Virtualization Boundary

[The five latencies in Table 1 fall 12.5 microseconds short of the total, and Figure 14 gives a different reduction range](reports/RosenBridge.en.md)

[PDF](papers/RosenBridge.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/qiu) · [Python](checks/RosenBridge.py)

## Tier 2 · Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations

[Without ZeRO at 38B, AITurbo wastes more XPU time than the paper’s Gemini baseline](reports/AITurbo.en.md)

[PDF](papers/AITurbo.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/hao) · [Python](checks/AITurbo.py)

## Tier 2 · Cost-efficient Archive Cloud Storage with Tape: Design and Deployment

[The tape-switch example gives 23.2 GB for 80 seconds at 360 MB/s, which yields 28.8 GB](reports/TapeOBS.en.md)

[PDF](papers/TapeOBS.pdf) · [FAST 2026](https://www.usenix.org/conference/fast26/presentation/wang) · [Python](checks/TapeOBS.py)

