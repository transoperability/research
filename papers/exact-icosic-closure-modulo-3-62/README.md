# Exact Icosic Closure Modulo 3^(62): Frobenius Block Factorization and Quadratic Balance Break

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25615777](https://doi.org/10.5281/zenodo.25615777) · [All versions: 10.5281/zenodo.25541640](https://doi.org/10.5281/zenodo.25541640) · [Zenodo record](https://zenodo.org/records/25615777)

**Keywords:** 3-adic power series, Hensel lifting, Frobenius factorization, Catalan numbers, Gauss factorial, quadratic balance, shifted factorial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact coefficient identity for the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶² = 381,520,424,476,945,831,628,649,898,809, opening the icosic (m = 20) truncation window at shifted precision h − 3 = 59. The icosic truncation (1 ≤ m ≤ 20) matches (y_(k) − γ_(k))/27 mod 3⁵⁹ identically on 0 ≤ k < 120 (0/120 mismatches), while truncating at m = 19 leaves exactly 42 mismatches starting at k = 40, distributed (12, 18, 12) modulo 3. Because 20 = 2 ⋅ 9 + 2 and Q₃(σ) = σ² + 2σ³ + 2σ⁴ ∈ 𝔽₃[σ], the Frobenius endomorphism yields Q₃(σ)²⁰ ≡ Q₃(σ⁹)²Q₃(σ)² (mod 3), factoring into 5 × 5 = 25 disjoint terms supported on 9j + {4, 5, 6, 7, 8} (4 ≤ j ≤ 8), with maximum shift 80, modulo-3 split (5, 10, 10), and residue counts {1: 13, 2: 12}. At block size B = 3¹³ = 1,594,323, an exact sub-block computation certifies BS₁ − B²e₂ ≡ 2 ⋅ 3⁶⁴ (mod 3⁶⁵) while P_(B)^(direct) = P_(B)^(quad) (mod 3⁶⁵). Base block m = 122 (y₃₆₆, y₃₆₇, y₃₆₈) is certified independently by direct Hensel series expansion, and the accompanying shifted-factorial algorithm evaluates the twin repunit tower transition window 45 ≤ m ≤ 50 (where m = 48 splits with lift digits (0, 1), m = 49 coincides at 3⁶¹, and m = 50 vanishes modulo 3⁶²). A standalone pure-Python exact integer verifier passes 73/73 checks deterministically in both normal and optimized modes (about 40 s CPU time).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-icosic-closure-modulo-3-62-reproduction-1.0.1.zip | 137,666 | `abd1c6106567331ddd5cf787a0d171d8a9109a05026ee43b0a9f712e28f36977` | [Zenodo](https://zenodo.org/records/25615777/files/exact-icosic-closure-modulo-3-62-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-icosic-closure-modulo-3-62.pdf](Jung_2026_exact-icosic-closure-modulo-3-62.pdf) | 106,815 | `29de9010618eb5423dc73d611689caa22b93c2cd9fcc7ec46de64aab4e10d6b5` | [Zenodo](https://zenodo.org/records/25615777/files/Jung_2026_exact-icosic-closure-modulo-3-62.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod381520424476945831628649898809_icosic.py` (-ISB, -ISBO): `passed=73 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615777](https://doi.org/10.5281/zenodo.25615777) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541641](https://doi.org/10.5281/zenodo.25541641) |

## Cite

```bibtex
@misc{jung25541640,
  author = {Jung, Henry Chan},
  title = {Exact Icosic Closure Modulo 3^(62): Frobenius Block Factorization and Quadratic Balance Break},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615777}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
