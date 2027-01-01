# Frobenius block factorization of a 3-adic power series modulo 3^(62)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25697306](https://doi.org/10.5281/zenodo.25697306) · [All versions: 10.5281/zenodo.25541640](https://doi.org/10.5281/zenodo.25541640) · [Zenodo record](https://zenodo.org/records/25697306)

**Keywords:** 3-adic power series, Hensel lifting, Frobenius factorization, Catalan numbers, Gauss factorial, quadratic balance, shifted factorial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact coefficient identity for the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶² = 381,520,424,476,945,831,628,649,898,809, opening the icosic (m = 20) truncation window at shifted precision h − 3 = 59. The icosic truncation (1 ≤ m ≤ 20) matches (y_(k) − γ_(k))/27 mod 3⁵⁹ identically on 0 ≤ k < 120 (0/120 mismatches), while truncating at m = 19 leaves exactly 42 mismatches starting at k = 40, distributed (12, 18, 12) modulo 3. Because 20 = 2 ⋅ 9 + 2 and Q₃(σ) = σ² + 2σ³ + 2σ⁴ ∈ 𝔽₃[σ], the Frobenius endomorphism yields Q₃(σ)²⁰ ≡ Q₃(σ⁹)²Q₃(σ)² (mod 3), factoring into 5 × 5 = 25 disjoint terms supported on 9j + {4, 5, 6, 7, 8} (4 ≤ j ≤ 8), with maximum shift 80, modulo-3 split (5, 10, 10), and residue counts {1: 13, 2: 12}. At block size B = 3¹³ = 1,594,323, an exact sub-block computation certifies BS₁ − B²e₂ ≡ 2 ⋅ 3⁶⁴ (mod 3⁶⁵) while P_(B)^(direct) = P_(B)^(quad) (mod 3⁶⁵); the balance pattern v₃(BS₁ − B²e₂) = 5a − 1 and defect pattern v₃(P_(B)^(direct) − P_(B)^(quad)) = 5a (both unit 2) hold for every a ≥ 2. Base block m = 122 (y₃₆₆, y₃₆₇, y₃₆₈) is certified independently by direct Hensel series expansion, and the accompanying shifted-factorial algorithm evaluates the twin repunit tower transition window 45 ≤ m ≤ 50 (where m = 48 splits with lift digits (0, 1), m = 49 coincides at 3⁶¹, and m = 50 vanishes modulo 3⁶²). A standalone pure-Python exact integer verifier passes 76/76 checks deterministically in both normal and optimized modes (about 1.4 s CPU time using sub-block remainder folding; --skip-b replays the first 50 checks in under a second).

Open question. Inter-block gap filling at 3⁶³. Question: Upon lifting from 3⁶² to 3⁶³ (M_(D) = 3⁶⁰, so the m = 20 term is seen modulo 9 with unit u₉ = 8), tabulate the v₃ = 59 layer of D − ∑_(m ≤ 19) on 0 ≤ k < 120: which inter-block gaps between 9j + {4, 5, 6, 7, 8} fill, and what is the residue split of the v₃ = 59 terms? Why it matters: Tests whether Frobenius block isolation is strictly a mod-3 phenomenon. Concrete test: Lift the Hensel and docosic-prefix series to h = 63. Falsification: Any nonzero term …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-icosic-closure-modulo-3-62-reproduction-1.0.4.zip |  | `229205d1158c7127ab623af38b369dc300959f224996f0aa09c9be4b20536b05` | [Zenodo](https://zenodo.org/records/25697306/files/exact-icosic-closure-modulo-3-62-reproduction-1.0.4.zip?download=1) |
| Jung_2026_exact-icosic-closure-modulo-3-62.pdf |  | `86f36a992eca55334e5b809930be498e8d9c961753f8aa14f43d65a40d790280` | [Zenodo](https://zenodo.org/records/25697306/files/Jung_2026_exact-icosic-closure-modulo-3-62.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod381520424476945831628649898809_icosic.py` (-ISB, -ISBO): `passed=76 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25697306](https://doi.org/10.5281/zenodo.25697306) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25682363](https://doi.org/10.5281/zenodo.25682363) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25670668](https://doi.org/10.5281/zenodo.25670668) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615777](https://doi.org/10.5281/zenodo.25615777) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541641](https://doi.org/10.5281/zenodo.25541641) |

## Cite

```bibtex
@misc{jung25541640,
  author = {Jung, Henry Chan},
  title = {Frobenius block factorization of a 3-adic power series modulo 3^(62)},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25697306}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
