# Global Uniqueness, Exact Monotonicity, and Algebraic Asymptotics of the Odd-Cycle Luce-Mixture Trisecant Curve

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25405124](https://doi.org/10.5281/zenodo.25405124) · [All versions: 10.5281/zenodo.25405123](https://doi.org/10.5281/zenodo.25405123) · [Zenodo record](https://zenodo.org/records/25405124)

**Keywords:** Luce mixtures, odd cycles, trisecants, monotonicity, uniqueness, implicit function theorem, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-weight construction of non-trivial K = 2 Luce-mixture trisecants on odd cycles C_(2m + 1) (m ≥ 2) within Suleymanov’s (2026, arXiv:2612.24954v1) identification framework, the cocycle condition collapses across all m ≥ 2 to the single scalar equation Φ(W, v) = R(W, W)²R(v, v)/(R(v, W)R(W, v)) = 1, where R(x, y) = (K(x, y) + x)/(K(x, y) − y) and K(x,y) = √(xy(x+y-1)). Previously, existence of a root W_(*) ∈ (34, 35) was established by interval arithmetic at the single slice v = 2. We prove two exact logarithmic-derivative identities that collapse the entire global geometry of Φ into elementary algebra: ()/(W) log (W, v) < 0 unconditionally for all (W, v) ∈ (1, ∞)², and ()/(v) log (W, v) > 0 for all W > v > 1. Consequently, for every v > 1 there exists a unique root W_(*)(v) ∈ (v, ∞) generating positive non-trivial K = 2 trisecants simultaneously on every C_(2m + 1) (m ≥ 2). Moreover, v ↦ W_(*)(v) is a C^(∞) strictly increasing diffeomorphism from (1, ∞) onto (W₀, ∞), with exact algebraic lower limit W₀ = (s₀² + 1)/2 ≈ 14.522739 (where s₀ is the unique positive root of the irreducible cubic s³ − 5s² − s − 3 = 0) and exact linear asymptote _v → ∞ W_*(v)/v = (2 + √(6))^2 = 10 + 4√(6) ≈ 19.797959.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-uniqueness-exact-monotonicity-algebraic-asymptotics-reproduction-1.0.0.zip | 102,284 | `acf2f72ea7463049ceff23f4898a0d722a4b207daf3df027fc853939b9984c11` | [Zenodo](https://zenodo.org/records/25405124/files/global-uniqueness-exact-monotonicity-algebraic-asymptotics-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_global-uniqueness-exact-monotonicity-algebraic-asymptotics.pdf](Jung_2026_global-uniqueness-exact-monotonicity-algebraic-asymptotics.pdf) | 90,782 | `64a583de88532ab86a614a40b65f10bed984f558c9f5d69e86928faeaa254bdb` | [Zenodo](https://zenodo.org/records/25405124/files/Jung_2026_global-uniqueness-exact-monotonicity-algebraic-asymptotics.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_odd_cycle_uniqueness.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405124](https://doi.org/10.5281/zenodo.25405124) |

## Cite

```bibtex
@misc{jung25405123,
  author = {Jung, Henry Chan},
  title = {Global Uniqueness, Exact Monotonicity, and Algebraic Asymptotics of the Odd-Cycle Luce-Mixture Trisecant Curve},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405124}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
