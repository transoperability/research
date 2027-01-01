# Sharper Eigenvalue-Ratio Thresholds and Dual-Cone Ceilings for Absolutely Undistillable NPT States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25613332](https://doi.org/10.5281/zenodo.25613332) · [All versions: 10.5281/zenodo.25554042](https://doi.org/10.5281/zenodo.25554042) · [Zenodo record](https://zenodo.org/records/25613332)

**Keywords:** quantum information, absolute undistillability, bound entanglement, Werner states, partial transpose, dual cone, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Johnston and Lovitz (arXiv:2612.34897v1) recently proved that bipartite quantum states can remain undistillable—and possess zero distillable secret key—under every global unitary conjugation, obtaining sufficient eigenvalue-ratio conditions λ_(max)/λ_(min) ≤ 1 + ε (Theorems 5, 7, and 9) from Faisal’s NPT bound-entangled Werner states (arXiv:2611.34921v2) via a trace-norm bound (Lemma 10) and a piecewise-quadratic inequality f_(d)(h) ≤ d/t_(d) (Lemma 11, Eq. (A5)). Here we solve the quadratic inequality f_(d)(h) ≤ R_(d)(p) = d(d + p)/(dp + 1) exactly across both parameter regimes (Theorem 1), removing all relaxation slack in their appendices. Combining this exact root with Faisal’s four-tier Table I bounds yields certified rational thresholds that strictly improve upon Theorem 5 for every d ≥ 3 and upon Theorem 7 for every d ≥ 8, while upgrading the universal-tier asymptotics from O(1/d) to O(1/√(d)) starting at d = 18 (Theorem 2). Two concrete witnesses fall strictly outside Johnston and Lovitz’s theorems yet are certified absolutely undistillable with zero distillable secret key: ω_(7, 3/20) = (20I − 3F₇)/959 (λ_(max)/λ_(min) = 23/17) and ω_(8, 3/22) = (22I − 3F₈)/1384 (λ_(max)/λ_(min) = 25/19). Finally, we prove two structural ceilings illuminating their Section V open questions without resolving them: even under the full Werner conjecture (t_(d) = 1/2), Lemma 11 cannot exceed ε = 2/(√(3d+1)-1) → 0 (Theorem 3A), whereas the covariant swap witness in Lemma 10 permits at most (2(dp+1))/((d-1)(1-p)) → (2p)/(1-p) (and 2 identically under the full Werner conjecture; Theorem 3B).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| johnston-lovitz-abs-undistill-reproduction-1.0.2.zip | 137,955 | `b6eac667fdc25e2c3099a5146184b021089470189dffb3d9f619c30b78ce88f5` | [Zenodo](https://zenodo.org/records/25613332/files/johnston-lovitz-abs-undistill-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_johnston-lovitz-abs-undistill.pdf](Jung_2026_johnston-lovitz-abs-undistill.pdf) | 113,247 | `f71184fd66c675a4ef8f3c994c81e6465f8e0da1e3cdff6b440001e2a8d7b305` | [Zenodo](https://zenodo.org/records/25613332/files/Jung_2026_johnston-lovitz-abs-undistill.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `JohnstonLovitz261234897AbsUndistill.lean`: `'BravoLM16B.swap_witness_p8_asymptotic_ceiling' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_johnston_lovitz_2612_34897_abs_undistill.c` (-O0, -O3): `TOTAL_FNV1A_64=4756e02f186f2f87`
- `verify_all_d_dominance.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `verify_johnston_lovitz_2612_34897_abs_undistill.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=4756e02f186f2f87`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25613332](https://doi.org/10.5281/zenodo.25613332) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25555455](https://doi.org/10.5281/zenodo.25555455) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25554043](https://doi.org/10.5281/zenodo.25554043) |

## Cite

```bibtex
@misc{jung25554042,
  author = {Jung, Henry Chan},
  title = {Sharper Eigenvalue-Ratio Thresholds and Dual-Cone Ceilings for Absolutely Undistillable NPT States},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613332}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
