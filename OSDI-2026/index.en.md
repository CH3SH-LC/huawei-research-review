# OSDI 2026 paper review

[中文](README.md) · [Publication listing](https://www.usenix.org/conference/osdi26/technical-sessions) · [Verification](VERIFY.md)

The reviews use the USENIX proceedings PDFs, counting the cover as page 1. The two checks concern mean event counts and the order of single-page latency reductions.

## Tier 2 · When Sampling Lies: Trustworthy Performance Profiling for Flat Workloads with Blink (Operational Systems)

[Four mean jank counts in Table 1 are incompatible with ten equally weighted runs](reports/Blink.en.md)

[PDF](papers/Blink.pdf) · [OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/devsot) · [Python](checks/Blink.py)

## Tier 3 · Blowfish: Elastic Virtual Machine Memory for Disaggregated Memory

[The two latency reductions appear in reverse order against the stated single-page baseline](reports/Blowfish.en.md)

[PDF](papers/Blowfish.pdf) · [OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/zhang-yulong) · [Python](checks/Blowfish.py)

