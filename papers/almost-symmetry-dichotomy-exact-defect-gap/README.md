# Almost-Symmetry Dichotomy, Exact Defect Gap, and Type-4 Inversion for <x, x-d, x-1, x+1>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25467709](https://doi.org/10.5281/zenodo.25467709) · [All versions: 10.5281/zenodo.25467708](https://doi.org/10.5281/zenodo.25467708) · [Zenodo record](https://zenodo.org/records/25467709)

**Keywords:** numerical semigroup, almost symmetric, Cohen-Macaulay type, symmetry defect, Frobenius number, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type, type inversion

## Abstract

For integers p ≥ 4 and d ≥ 2, let S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ with x = pd + 2. A numerical semigroup S is almost symmetric if its symmetry defect sd (S) = 2g(S) − F(S) − 1 equals t(S) − 1, where g(S) is the genus, F(S) is the Frobenius number, and t(S) = |PF (S)| is the Cohen–Macaulay type. We define the almost-symmetry gap Δ(S) = sd (S) − (t(S) − 1) = 2g(S) − F(S) − t(S) ≥ 0 and classify it completely across all p ≥ 4 and d ≥ 2. First, we prove a sharp almost-symmetry dichotomy: S(p, d) is almost symmetric (Δ(S) = 0) if and only if it is symmetric (t(S) = 1, sd (S) = 0). Second, we show that Δ(S) = 1 never occurs and that Δ(S) = 2 holds precisely at (p, d) ∈ {(6, 3), (4, 4)}, both of type 2. Third, we derive exact closed-form minimum gaps for every parity and type class, uncovering a surprising type-4 inversion: for every even d ≥ 6, the minimum gap among type-4 semigroups (Δ_(min, 4) = 11d/2 − 8, attained uniquely at p = 5 for d ≥ 6) is strictly smaller than the minimum gap among type-3 semigroups (Δ_(min, 3) = 26 for d = 6, and 13d/2 − 11 for even d ≥ 8). All theorems and benchmark witnesses are verified by a pure-integer standard-library script with zero floating-point arithmetic, zero division/modulo operators, and dual-mode reproducibility.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_almost-symmetry-dichotomy-exact-defect-gap.pdf |  | `aad4c01e545c92544c3410411051a51ef46217eb849e9af7b2c4b1928c2a3793` | [Zenodo](https://zenodo.org/records/25467709/files/Jung_2026_almost-symmetry-dichotomy-exact-defect-gap.pdf?download=1) |
| almost-symmetry-dichotomy-exact-defect-gap-reproduction-1.0.0.zip |  | `a4d7b924b6f0337367f17c4b4a5be79f827d72c8a13899147a5912f0afab5325` | [Zenodo](https://zenodo.org/records/25467709/files/almost-symmetry-dichotomy-exact-defect-gap-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq61.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS (neg=False)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467709](https://doi.org/10.5281/zenodo.25467709) |

## Cite

```bibtex
@misc{jung25467708,
  author = {Jung, Henry Chan},
  title = {Almost-Symmetry Dichotomy, Exact Defect Gap, and Type-4 Inversion for <x, x-d, x-1, x+1>},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467709}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
