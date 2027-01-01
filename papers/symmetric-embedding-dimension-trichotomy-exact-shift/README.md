# The Symmetric Embedding-Dimension Trichotomy: Exact Shift-Intersection Decomposition of Apery Sumsets and Sharp Realizable One-Step Hole-Burst Ceilings on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25455521](https://doi.org/10.5281/zenodo.25455521) · [All versions: 10.5281/zenodo.25455520](https://doi.org/10.5281/zenodo.25455520) · [Zenodo record](https://zenodo.org/records/25455521)

**Keywords:** numerical semigroup, symmetric semigroup, embedding dimension, Apery set, arithmetic progression, syzygy box, Cauchy-Lorentz matrix, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a complete positive syzygy box V ∈ ℤ_(≥ 1)^(e) over a primitive numerical semigroup S(a) = ⟨a₀, …, a_(e − 1)⟩ is expanded by a single coordinate step V ↦ V + e_(k), the newly minted palindromic holes are counted by the Apéry-sumset multiplicity μ_(a_(k))(δ(V) + a_(k)), which is bounded universally by a_(k) − 1 because δ(V) ∈ S(a) forbids the w = 0 pairing. Earlier work established that every coprime pair (e = 2) attains this a_(k) − 1 ceiling on both coordinates, whereas higher-dimensional symmetric complete intersections drop strictly below a_(k) − 1. We resolve this phenomenon completely by proving an exact embedding-dimension trichotomy for all symmetric numerical semigroups. First, symmetry transforms every Apéry-sumset multiplicity into a shift self-intersection μ_(m)(δ + m) = |Ap (S(a), m) ∩ (Ap (S(a), m) + t)| = m − r_(m)(|t|) at the nonzero shift t = δ − g_(F)(a), where r_(m)(d) counts the maximal arithmetic progressions of common difference d partitioning Ap (S(a), m). Second, the resulting realizable drop Δ_(a_(k))(a):= a_(k) − max_(δ ∈ S(a))μ_(a_(k))(δ + a_(k)) = min_(d ≥ 1)r_(a_(k))(d) obeys a sharp universal trichotomy: Δ_(a_(k))(a) = 1 if and only if e(S(a)) = 2; Δ_(a_(k))(a) ≥ 2 for e(S(a)) = 3 (sharp on the infinite complete-intersection family T_(m) = ⟨4, 6, 2m + 1⟩); and Δ_(a_(k))(a) ≥ 3 for every e(S(a)) ≥ 4, where the constant barrier 3 is sharp for every embedding dimension e ≥ 4 via the infinite symmetric family S_(e) = ⟨e + 1, e + 2, …, 2e⟩ under the unit shift d = 1 ∉ S_(e), refuting the naive linear conjecture Δ_(a_(k))(a) ≥ e − 1 starting at e = 5. Third, we construct explicit complete positive syzygy boxes realizing both infinite families and verify simultaneous rank-0 Cauchy–Lorentz extinction across all ceiling holes using a standalone pure-integer and exact-rational verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| symmetric-embedding-dimension-trichotomy-exact-shift-reproduction-1.0.0.zip |  | `4e71d83e60c35eeaefe37e1200ba065ecd5fe8b85c1797bea077ef4c9ff1e31e` | [Zenodo](https://zenodo.org/records/25455521/files/symmetric-embedding-dimension-trichotomy-exact-shift-reproduction-1.0.0.zip?download=1) |
| Jung_2026_symmetric-embedding-dimension-trichotomy-exact-shift.pdf |  | `fe7bef8887bd0364a1cbb18a04e4c0b655970f40d8fe23a610cddabe1ef8286e` | [Zenodo](https://zenodo.org/records/25455521/files/Jung_2026_symmetric-embedding-dimension-trichotomy-exact-shift.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_symembdrop.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_symembdrop.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25455521](https://doi.org/10.5281/zenodo.25455521) |

## Cite

```bibtex
@misc{jung25455520,
  author = {Jung, Henry Chan},
  title = {The Symmetric Embedding-Dimension Trichotomy: Exact Shift-Intersection Decomposition of Apery Sumsets and Sharp Realizable One-Step Hole-Burst Ceilings on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25455521}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
