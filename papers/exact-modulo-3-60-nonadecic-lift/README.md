# Exact Modulo 3^(60) Nonadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Second Nonadecic Level, Gap Refill of Q9(σ)^(19), and B = 3^(13) Stability

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25612396](https://doi.org/10.5281/zenodo.25612396) · [All versions: 10.5281/zenodo.25541855](https://doi.org/10.5281/zenodo.25541855) · [Zenodo record](https://zenodo.org/records/25612396)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact modulo, nonadecic lift, generating series

## Abstract

We lift the exact coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶⁰, the second level of the nonadecic window at shifted precision h − 3 = 57. The nonadecic truncation (1 ≤ m ≤ 19) closes modulo 3⁵⁷ (0/120 mismatches), while truncating at m = 18 leaves exactly 50 mismatches starting at k = 38, distributed (23, 6, 21) modulo 3. Stratifying by 3-adic valuation decomposes these 50 terms into the 25-term v₃ = 55 core (12, 0, 13) inherited from 3⁵⁹ and a new 25-term v₃ = 56 lift (11, 6, 8) that breaks the k ≡ 1 (mod 3) vanishing. Modulo 9, Q₉(σ) = σ² + 2σ³ + 2σ⁴ + 6σ⁵ yields a 33-term support for Q₉(σ)¹⁹ (mod 9) on [38, 77] with exact (11, 11, 11) equipartition modulo 3: 15 unit terms (5, 5, 5) preserving the five disjoint Frobenius blocks 9j + {2, 3, 4} (4 ≤ j ≤ 8) and 18 multiples of 3 (6, 6, 6) partially filling the inter-block gaps, leaving 7 interior zero shifts. The block size B = 3¹³ = 1,594,323, introduced at 3⁵⁹, remains valid at this level: BS₁ − B²e₂ ≡ 0 (mod 3⁶³) and P_(B)^(direct) ≡ P_(B)^(quad) (mod 3⁶³). Along the twin repunit tower 31 ≤ m ≤ 48, the fast evaluator reports coincidence at m = 47 with common value 3⁵⁹ (v₃ = 59) and vanishing at m = 48. A read-only verifier, whose truncation check compares against direct coefficients ((y_(k) − γ_(k)) mod 3⁶⁰)/27 rather than a partial sum, passes 95/95 exact checks in normal and optimized modes and exposes built-in mutation controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-modulo-3-60-nonadecic-lift.pdf](Jung_2026_exact-modulo-3-60-nonadecic-lift.pdf) | 122,202 | `b3a76af914be60dc95230bf2b7b4e94f1f8859dd6894fe0ef526f73cd6c3a9d0` | [Zenodo](https://zenodo.org/records/25612396/files/Jung_2026_exact-modulo-3-60-nonadecic-lift.pdf?download=1) |
| exact-modulo-3-60-nonadecic-lift-reproduction-1.0.1.zip | 157,799 | `3fb31ac6daff21fb3bb762bf85834ec0c8c072ca06459cd72eec915bbe7a1050` | [Zenodo](https://zenodo.org/records/25612396/files/exact-modulo-3-60-nonadecic-lift-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod42391158275216203514294433201_nonadecic.py` (-ISB, -ISBO): `passed=95 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25612396](https://doi.org/10.5281/zenodo.25612396) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541856](https://doi.org/10.5281/zenodo.25541856) |

## Cite

```bibtex
@misc{jung25541855,
  author = {Jung, Henry Chan},
  title = {Exact Modulo 3^(60) Nonadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Second Nonadecic Level, Gap Refill of Q9(σ)^(19), and B = 3^(13) Stability},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25612396}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
