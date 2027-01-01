# Jitter-Aware Hyperbolic and Water-Filling Bounds for Rate-Monotonic Scheduling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25795316](https://doi.org/10.5281/zenodo.25795316) · [All versions: 10.5281/zenodo.25615816](https://doi.org/10.5281/zenodo.25615816) · [Zenodo record](https://zenodo.org/records/25795316)

**Keywords:** Rate-Monotonic Scheduling, release jitter, hyperbolic bound, water-filling, utilization bound, real-time systems, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Deppert, Jansen, Loose, Pirotton, and Schiller (arXiv:2612.35888v1, 2026) extended the classical Liu–Layland utilization bound to implicit-deadline sporadic tasks with release jitter J_(k) satisfying the natural constraint 0 ≤ J_(k) ≤ T_(k) − C_(k), proving that total utilization U ≤ (1 − s)n(2^(1/n) − 1) (where s = max_(k)J_(k)/T_(k) < 1) guarantees Rate-Monotonic (RM) schedulability and is tight for equal rational jitter ratios. Addressing three of the analytical open questions in their Section 5, we prove four main theorems and a high-jitter limit corollary within the same single-processor implicit-deadline model. First, we establish a jitter-aware hyperbolic schedulability test whose global form _k=1^n (1 + U_k/(1-s)) ≤ 2 recovers Bini–Buttazzo–Buttazzo (2003) at s = 0 and strictly dominates (1 − s)n(2^(1/n) − 1) for every n ≥ 2 and s ∈ [0, 1). Second, we derive an explicit water-filling per-vector utilization bound U_(WF)(σ) that guarantees RM schedulability for every jitter-ratio vector σ ∈ [0, 1)^(n) and is best possible over all task sets with natural jitter constraint whenever n ≥ 2, σ₁ ≥ … ≥ σ_(n) is rational, and 1 − σ₂ ≤ 2(1 − σ₁). Third, when at most one task has nonzero jitter (σ = se_(r)), we prove an explicit single-jitter bound U_(1 − jit)(n, s) = n(2(1 − s))^(1/n) − (n − s) for s ≤ 1/2 and 1 − s for s ≥ 1/2 that is universally sufficient for all positions r, strictly exceeds (1 − s)n(2^(1/n) − 1) for all s ∈ (0, 1) (by +44.3% asymptotically at s = 1/2), and is tight for all r on rational s ∈ [0, 1/2] and for all r ≥ 2 on rational s ∈ [1/2, 1). Fourth, for n = 2 with jitter on the higher-priority task (σ = (s, 0)), we prove the exact tight bound U^(*)((s, 0)) = min (s, (2s² − 4s + 3)/(3 − 2s)) on [1/2, 1), exposing a sharp priority-order phase transition at s = 1/2 where U^(*)((0, s)) = 1 − s → 0 while U^(*)((s, 0)) → 1 as s → 1. Finally, for every n ≥ 2 and high-priority single jitter σ = (s, 0, …, 0), we prove (5s − 4)(n − 1)(2^(1/(n − 1)) − 1) ≤ U^(*)((s, 0, …, 0)) ≤ (n − 1)(2^(1/(n − 1)) − 1) for s ∈ (4/5, 1), settling lim_(s → 1⁻)U^(*)((s, 0, …, 0)) = (n − 1)(2^(1/(n − 1)) − 1). The complexity question in the intermediate range (1 − s)ln 2 < c ≤ ln 2 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| jitter-aware-hyperbolic-bounds-water-filling-reproduction-1.0.2.zip |  | `3b1ad8b9e8930a477f8a780eb0c25be690c97a66e84ba6a96cb5b1d2b0728b3a` | [Zenodo](https://zenodo.org/records/25795316/files/jitter-aware-hyperbolic-bounds-water-filling-reproduction-1.0.2.zip?download=1) |
| Jung_2026_jitter-aware-hyperbolic-bounds-water-filling.pdf |  | `3dc8ea06f18faf5743d69c51d0c8065eff08f3b018ffb1fabf5b532958c31fe8` | [Zenodo](https://zenodo.org/records/25795316/files/Jung_2026_jitter-aware-hyperbolic-bounds-water-filling.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `rta.py`, `verify_c99.out`, `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c`, `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py`, `verify_python.out`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean`: ` Quot.sound]`
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c` (-O0, -O3): `TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`
- `rta.py` (-ISB, -ISBO): `COR5_LB_TESTED=15896 COR5_LB_FAIL=0 COR5_UB_WITNESS=UNSCHED THM3_R1_HALF_N34=UNSCHED THM2_RM_ORDER=OK`
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25795316](https://doi.org/10.5281/zenodo.25795316) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651302](https://doi.org/10.5281/zenodo.25651302) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615817](https://doi.org/10.5281/zenodo.25615817) |

## Cite

```bibtex
@misc{jung25615816,
  author = {Jung, Henry Chan},
  title = {Jitter-Aware Hyperbolic and Water-Filling Bounds for Rate-Monotonic Scheduling},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25795316}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
