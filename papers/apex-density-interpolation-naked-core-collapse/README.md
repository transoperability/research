# Apex-Density Interpolation of Naked-Core Collapse and Triangle-Sensitive Local-Star Stability in Regular-Apex Wheel Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25795451](https://doi.org/10.5281/zenodo.25795451) · [All versions: 10.5281/zenodo.25466035](https://doi.org/10.5281/zenodo.25466035) · [Zenodo record](https://zenodo.org/records/25795451)

**Keywords:** avg-EQ, regular-apex wheel, apex density, local-star stability, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

Two 16-vertex all-P₁ hub-cluster networks with identical 5-apex, 3-cycle cores behave oppositely under the average-neighborhood egalitarian (avg-EQ) hedonic game: the independent-apex wheel I_5,8 = K_5 + C_3 is strictly core-stable (SC(G)), whereas adding a 5-cycle among the apexes (C₅ + C₃) triggers immediate collapse to the 8-vertex naked core. Conversely, at k = 2, r = 6 (N = 16), adding a single edge between the two apexes flips I_2,8 = K_2 + C_6 from naked-core collapse to SC(G)-stability in W_(2, 8) = K₂ + C₆. To explain both opposite shifts within a single framework, we analyze the d-regular apex wheel family C_(k, d, r) = R_(k, d) + C_(r) (k ≥ 2, 0 ≤ d ≤ k − 1 with kd even, r = m − k ≥ 3), which stepwise interpolates between I_(k, m) (d = 0) and W_(k, m) (d = k − 1). Theorem 1 establishes exact closed-form payoff-gap identities for both apex and rim vertices at general branch order N = (ℓ + 1)m. At minimal order N = 2m, increasing d erodes the r = 3 rim veto linearly via P_(rim)(k, d, 3) = k³ − (2d + 1)k² − (7d + 14)k + 6 (pushing the veto threshold from k ≥ 5 at d = 0 to k ≥ 8 at d = 1 and k ≥ 9 at d = 2), while on the upper apex boundary (r = ck, d = αk), the cubic factor (1 + c)k³ cancels to yield the exact asymptotic curve c(α) = 1 + √(1+α^2), bridging 2 (d = 0) and 1+√(2) (d = k − 1); we also prove that the finite-k apex threshold r^(*)(k, d) is non-decreasing in d for every k ≥ 3, making k = 2 (r^(*) = 7, 6) the unique inversion. Theorem 2 proves that heavy-rim local-star immunity is completely invariant to d and to the internal structure of R_(k, d), whereas the heavy-apex local-star slope σ_(apex) = (k − d − 1)(r − 2) + d(d − 1) − 2t(a₀) ≥ 0 depends explicitly on the local triangle count t(a₀) while preserving strict local-star immunity (gap ≥ 20) across all k ≥ 2, 0 ≤ d ≤ k − 1, and r ≥ 3—and across every arbitrary simple apex graph H on k ≥ 2 vertices. For non-regular apex backbones H, the naked-core apex gap acquires the single heterogeneity correction (d_(a)² − s_(a)) while the rim gap depends only on |E(H)|. All identities (12,374 regular-grid checks plus exact monotonicity, divisibility, and non-regular backbone checks), 13 exhaustive connected-coalition SC(G) checks, 5 non-circulant/sharp-bound checks, and 2 negative controls are verified in exact rational arithmetic (with the four N = 16 headline cases also holding over all 2¹⁶ subsets).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_apex-density-interpolation-naked-core-collapse.pdf |  | `9e2a5e825fbd12f2eeebb46d247bf56050bd2d0150e79d22e6a674b444ec439b` | [Zenodo](https://zenodo.org/records/25795451/files/Jung_2026_apex-density-interpolation-naked-core-collapse.pdf?download=1) |
| apex-density-interpolation-naked-core-collapse-reproduction-1.0.4.zip |  | `04c286ea687fece4b10130fe588c02200a4cb3e86fcd2a6e1d791d1f2086764e` | [Zenodo](https://zenodo.org/records/25795451/files/apex-density-interpolation-naked-core-collapse-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_reg_apex_wheel_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=12374 INSTANCE_CHECKS=13 EXTRA_CHECKS=5 EXT_CHECKS=161 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25795451](https://doi.org/10.5281/zenodo.25795451) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25790059](https://doi.org/10.5281/zenodo.25790059) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25788866](https://doi.org/10.5281/zenodo.25788866) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25481391](https://doi.org/10.5281/zenodo.25481391) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466036](https://doi.org/10.5281/zenodo.25466036) |

## Cite

```bibtex
@misc{jung25466035,
  author = {Jung, Henry Chan},
  title = {Apex-Density Interpolation of Naked-Core Collapse and Triangle-Sensitive Local-Star Stability in Regular-Apex Wheel Clusters under avg-EQ},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25795451}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
