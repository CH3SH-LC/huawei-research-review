# NSDI 2026 paper review

[中文](README.md) · [Publication listing](https://www.usenix.org/conference/nsdi26/technical-sessions) · [Verification](VERIFY.md)

The reviews use the USENIX proceedings PDFs, counting the cover as page 1. Five papers cover two limitations of an algorithm or proof, two numerical discrepancies and one table separator.

## Tier 2 · A Fast Solver-Free Algorithm for Traffic Engineering in Large-Scale Data Center Network

[Algorithm 3 can miss the optimal split when two paths share a link](reports/SSDO.en.md)

[PDF](papers/SSDO.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/mao) · [Python](checks/SSDO.py)

## Tier 2 · PolicyCache: Intra-flow Learning in Congestion Control

[The convergence proof gives an empty steady-state interval for one flow](reports/PolicyCache.en.md)

[PDF](papers/PolicyCache.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/shen) · [Python](checks/PolicyCache.py)

## Tier 2 · Supercharging Packet-level Network Simulation of Large Model Training via Memoization and Fast-Forwarding

[Nine hours to five minutes implies a 108-fold speedup](reports/Wormhole.en.md)

[PDF](papers/Wormhole.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/long) · [Python](checks/Wormhole.py)

## Tier 2 · Hierarchical Integration of WebAssembly in Serverless for Efficiency and Interoperability

[Pod creations fall by less than 98% in two of four comparisons](reports/Wasabi.en.md)

[PDF](papers/Wasabi.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/baqershahi) · [Python](checks/Wasabi.py)

## Tier 3 · DistVS: Large-scale Vector Search with Compute-Memory Disaggregation

[Table 3 prints a decimal point in place of a thousands separator for Deep](reports/DistVS.en.md)

[PDF](papers/DistVS.pdf) · [NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/yin) · [Python](checks/DistVS.py)

