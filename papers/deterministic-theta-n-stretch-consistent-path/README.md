# Deterministic Theta(√n) Stretch for Consistent Path Systems and Connected Topological-Minor Closure

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25595230](https://doi.org/10.5281/zenodo.25595230) · [All versions: 10.5281/zenodo.25595229](https://doi.org/10.5281/zenodo.25595229) · [Zenodo record](https://zenodo.org/records/25595230)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, consistent path systems, metric approximation, stretch

## Abstract

We address two open problems of Cizma and Linial (arXiv:2601.21982v2, 2026) on metric approximations of consistent path systems. First, for every integer q ≥ 3, we construct an explicit deterministic translation-invariant consistent path system 𝒫_(q) on K_(q² + 1) using the four-element generating set X = {±1, ±q} ⊂ ℤ_(q² + 1) with axis length m = q − 1 and shortcut length d = 2. Plugging X into Lemma 4.2 of Cizma and Linial already removes the polylogarithmic factor from their (√(n)) probabilistic lower bound, giving Δ(𝒫_(q)) ≥ (q − 1)/8; tightening Lemma 4.2 by replacing the sum over X with its maximizer removes the |X| denominator and combines with an exact evaluation of the unweighted Cayley graph metric on Cay (ℤ_(q² + 1), X) to yield the exact stretch Δ(𝒫_(q)) = (q − 1)/2. Extending 𝒫_(q) by direct edges gives, for every n ≥ 10, a consistent n-point path system 𝒫_(n) satisfying (⌊√(n-1)⌋ - 1)/2 ≤ max Δ(P_n) ≤ 2√(n), closing the polylogarithmic gap in the first bullet of Open Problem 6.1 in order while leaving the leading constant open in [1/2, 2] (the second bullet of Open Problem 6.1 is not addressed). We also record a pigeonhole ceiling m ≤ ⌊√(n)⌋ - 1 on the disjoint axis length of any two-generator cyclic construction (bounding axis length only, not Δ). Second, for every real t ≥ 1, we prove that the union class 𝒢_(t):= ⋃_(n ≥ 1)𝒢_(n, t) of graphs whose consistent path systems are all t-metric is closed under taking connected topological minors, adapting the subdivision lift of Cizma and Linial (DCG 68, 2022, Proposition 5.1) to α-metrics via metric restriction. This resolves the topological-minor half of Open Problem 6.4; minor-closure remains open for every t ≥ 1, including t = 1. Companion exact verification scripts in Python and C, an independent exact checker, and a Lean 4 file covering supporting integer lemmas are included.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| deterministic-theta-n-stretch-consistent-path-reproduction-1.0.0.zip | 166,441 | `1e412af80a29e247c27914f15da59c141f3bd8069658f5b6d9c868af9f713c4a` | [Zenodo](https://zenodo.org/records/25595230/files/deterministic-theta-n-stretch-consistent-path-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_deterministic-theta-n-stretch-consistent-path.pdf](Jung_2026_deterministic-theta-n-stretch-consistent-path.pdf) | 136,098 | `f33cbf8341c81c14ce6df5636292ddcc2ac6f6116919f568c1959161a5033c1e` | [Zenodo](https://zenodo.org/records/25595230/files/Jung_2026_deterministic-theta-n-stretch-consistent-path.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_path_systems.py`, `cizma_linial_2601_21982_metric_path_systems.lean`, `main.tex`, `verify_cizma_linial_2601_21982.c`, `verify_cizma_linial_2601_21982.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `cizma_linial_2601_21982_metric_path_systems.lean`: `'CizmaLinial260121982.thm16_abelian_2gen_pigeonhole_count' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_cizma_linial_2601_21982.c` (-O0, -O3): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=e2fc973dd8ac5ef1`
- `check_independent_path_systems.py` (-ISB, -ISBO): `SUMMARY total=78 fail=0`
- `verify_cizma_linial_2601_21982.py` (-ISB, -ISBO): `SUMMARY|PASSED=60|FAILED=0|TOTAL=60|FNV1A_64=e2fc973dd8ac5ef1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25595230](https://doi.org/10.5281/zenodo.25595230) |

## Cite

```bibtex
@misc{jung25595229,
  author = {Jung, Henry Chan},
  title = {Deterministic Theta(√n) Stretch for Consistent Path Systems and Connected Topological-Minor Closure},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25595230}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
