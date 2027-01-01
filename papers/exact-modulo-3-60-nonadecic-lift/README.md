# Exact 3-adic Lift of a Generating Series Modulo 3^(60)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25842643](https://doi.org/10.5281/zenodo.25842643) · [All versions: 10.5281/zenodo.25541855](https://doi.org/10.5281/zenodo.25541855) · [Zenodo record](https://zenodo.org/records/25842643)

**Keywords:** 3-adic Hensel lift, generating series, Catalan numbers, multiple harmonic sums, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶⁰, the second level of the nonadecic window at shifted precision h − 3 = 57. The nonadecic truncation (1 ≤ m ≤ 19) closes modulo 3⁵⁷ (0/120 mismatches), while truncating at m = 18 leaves exactly 50 mismatches starting at k = 38, distributed (23, 6, 21) modulo 3. Stratifying by 3-adic valuation decomposes these 50 terms into the 25-term v₃ = 55 core (12, 0, 13) inherited from 3⁵⁹ and a new 25-term v₃ = 56 lift (11, 6, 8) that breaks the k ≡ 1 (mod 3) vanishing. Modulo 9, Q₉(σ) = σ² + 2σ³ + 2σ⁴ + 6σ⁵ yields a 33-term support for Q₉(σ)¹⁹ (mod 9) on [38, 77] with exact (11, 11, 11) equipartition modulo 3: 15 unit terms (5, 5, 5) preserving the five disjoint Frobenius blocks 9j + {2, 3, 4} (4 ≤ j ≤ 8) and 18 multiples of 3 (6, 6, 6) partially filling the inter-block gaps, leaving 7 interior zero shifts. For block size B = 3¹³ = 1,594,323, exact 3-adic shift-lifting modulo 3⁷² certifies BS₁ − B²e₂ ≡ 0 (mod 3⁶⁴) with exact valuation v₃(BS₁ − B²e₂) = 64 (leading base-3 digit 2, quotient ≡ 11 (mod 27)) and P_(B)^(direct) ≡ P_(B)^(quad) (mod 3⁶⁵) with exact valuation v₃(P_(B)^(direct) − P_(B)^(quad)) = 65 (leading base-3 digit 2). Along the twin repunit tower 31 ≤ m ≤ 48, the fast evaluator reports coincidence at m = 47 with common value 3⁵⁹ (v₃ = 59) and vanishing at m = 48. A read-only verifier, updated with explicit Hensel factorization residual checks and exact shift-lifting, passes 115/115 exact checks in normal and optimized modes in under two seconds on the record machine and exposes three single-mutation controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-modulo-3-60-nonadecic-lift.pdf |  | `7f8f4d5c940081cc44fa2ebb88b59cbda5dc3e7218b3cb798ca26fa7b454d819` | [Zenodo](https://zenodo.org/records/25842643/files/Jung_2026_exact-modulo-3-60-nonadecic-lift.pdf?download=1) |
| exact-modulo-3-60-nonadecic-lift-reproduction-1.0.3.zip |  | `9573279212829840b471f861a6c509d452c0d523202524a6d977f7664a292609` | [Zenodo](https://zenodo.org/records/25842643/files/exact-modulo-3-60-nonadecic-lift-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod42391158275216203514294433201_nonadecic.py` (-ISB, -ISBO): `passed=115 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25842643](https://doi.org/10.5281/zenodo.25842643) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25730516](https://doi.org/10.5281/zenodo.25730516) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25612396](https://doi.org/10.5281/zenodo.25612396) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541856](https://doi.org/10.5281/zenodo.25541856) |

## Cite

```bibtex
@misc{jung25541855,
  author = {Jung, Henry Chan},
  title = {Exact 3-adic Lift of a Generating Series Modulo 3^(60)},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25842643}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
