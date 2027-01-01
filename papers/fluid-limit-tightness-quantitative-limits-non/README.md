# Fluid-Limit Tightness and Quantitative Limits of Non-Clairvoyant LLM Scheduling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25821136](https://doi.org/10.5281/zenodo.25821136) · [All versions: 10.5281/zenodo.25821135](https://doi.org/10.5281/zenodo.25821135) · [Zenodo record](https://zenodo.org/records/25821136)

**Keywords:** LLM scheduling, KV-cache, non-clairvoyant scheduling, preemption, Smallest Volume First, Time-Asymmetry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Jerry Bao’s Logical Serving Model (arXiv:2612.35423v1), we prove four exact results: (1) in the fluid / α → 0 limit with an explicit randomized inverse-memory discrete bridge, volume-balanced preemptive serving (V-PS) and age-first FB achieve mean latency strictly below 2 OPT, closing the 2 − ε barrier of Theorem 3.2; (2) in contrast to Bao’s clairvoyant Section 10 takeaway, removing preemption in the non-clairvoyant regime yields a Θ(L) barrier under quadratic KV-cache growth; (3) assuming a uniform lower bound s_(i)/o_(i) ≥ γ across all requests sharpens SVF to 1 + 1/(2γ + 1) while SJF/SPF hit √(R); and (4) an explicit equal-volume family at fixed α = 5/7 yields a permanent 4/3 gap for Time-Asymmetry, quantifying the necessity of α → 0 in Theorem 7.1.

Open question. Under nonzero KV-cache recomputation/offload preemption cost κ(s + k), finding the exact minimax ratio interpolating between 2 (Theorem (in the paper)) and Θ(L) (Theorem (in the paper)) remains open. Likewise, finding the exact supremum of T̄^(TA)/T̄^(OPT) at fixed α ≤ 1/2 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_fluid-limit-tightness-quantitative-limits-non.pdf |  | `ee17e419a8a429c346cd02f8454bc5afca31b4540f846c025ca606fab444fd20` | [Zenodo](https://zenodo.org/records/25821136/files/Jung_2026_fluid-limit-tightness-quantitative-limits-non.pdf?download=1) |
| fluid-limit-tightness-quantitative-limits-non-reproduction-1.0.0.zip |  | `62aaf13453992985e5913c97c78e830e96935d02e69dae7d1366874d61b8b8d8` | [Zenodo](https://zenodo.org/records/25821136/files/fluid-limit-tightness-quantitative-limits-non-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_llm_scheduling.c` (-O0, -O3): `T4B_M6_TA_VS_OPT=17/12`
- `verify_llm_scheduling.lean`: `'AlphaPkg255.thm16_ta_small_5req_m6_exact_separation' does not depend on any axioms`
- `verify_llm_scheduling.py` (-ISB, -ISBO): `T4B_M6_TA_VS_OPT=17/12`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821136](https://doi.org/10.5281/zenodo.25821136) |

## Cite

```bibtex
@misc{jung25821135,
  author = {Jung, Henry Chan},
  title = {Fluid-Limit Tightness and Quantitative Limits of Non-Clairvoyant LLM Scheduling},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821136}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
