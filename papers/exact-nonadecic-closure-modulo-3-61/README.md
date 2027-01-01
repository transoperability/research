# Exact Nonadecic Closure Modulo 3^(61): Complete Modulo-27 Support and Third-Layer Equipartition Breaking

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25627789](https://doi.org/10.5281/zenodo.25627789) · [All versions: 10.5281/zenodo.25539532](https://doi.org/10.5281/zenodo.25539532) · [Zenodo record](https://zenodo.org/records/25627789)

**Keywords:** 3-adic Hensel series, Catalan numbers, nonadecic closure, modulo-27 support, equipartition breaking, harmonic sums, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶¹ = 127,173,474,825,648,610,542,883,299,603, the third and closing level of the pure nonadecic window at shifted precision h − 3 = 58. The nonadecic truncation (1 ≤ m ≤ 19) closes identically modulo 3⁵⁸ (0/120 mismatches on the tested window 0 ≤ k < 120), while truncating at m = 18 leaves exactly 66 mismatches on 0 ≤ k < 120 starting at k = 38, distributed (24, 16, 26) modulo 3. Stratifying by 3-adic valuation splits these 66 terms into the 25-term v₃ = 55 core (12, 0, 13), the 25-term v₃ = 56 lift (11, 6, 8), and a new 16-term v₃ = 57 top layer (1, 10, 5) dominated by k ≡ 1 (mod 3). Modulo 27, Q₂₇(σ) = 10σ² + 20σ³ + 20σ⁴ + 24σ⁵ yields 38 nonzero terms in Q₂₇(σ)¹⁹ (mod 27) on [38, 77] (with all coefficients of degrees 78–95 vanishing modulo 27), leaving only two interior zero shifts, {46, 70}. Both the 15 unit terms (5, 5, 5) and the 18 valuation-1 terms (6, 6, 6) preserve exact modulo-3 equipartition, whereas the 5 valuation-2 terms split (2, 0, 3), breaking the total split to (13, 11, 14). The block size B = 3¹³ = 1,594,323 satisfies quadratic stability through modulus 3⁶⁴ inside the verifier. Along the twin repunit tower 44 ≤ m ≤ 49, the verifier’s shifted-factorial extractor (sanity-checked against the direct series at k ∈ {70, 85,119}) reports exact coincidence shifting to m = 48 with common value 2 ⋅ 3⁶⁰ (v₃ = 60) and vanishing at m = 49. An independent read-only verifier passes 75/75 exact checks identically in both normal and optimized modes.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-nonadecic-closure-modulo-3-61-reproduction-1.0.1.zip | 136,595 | `dcc8fe94230d5353f27a51a92d57946889a7190b86b5a8ae66f0ed5dfbd8ff2a` | [Zenodo](https://zenodo.org/records/25627789/files/exact-nonadecic-closure-modulo-3-61-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-nonadecic-closure-modulo-3-61.pdf](Jung_2026_exact-nonadecic-closure-modulo-3-61.pdf) | 104,796 | `fa8ce3b2b2034d6a49843514fe2477c1bd573cbab0f856d77418e1baf96bb378` | [Zenodo](https://zenodo.org/records/25627789/files/Jung_2026_exact-nonadecic-closure-modulo-3-61.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod127173474825648610542883299603_nonadecic.py` (-ISB, -ISBO): `passed=75 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25627789](https://doi.org/10.5281/zenodo.25627789) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25539533](https://doi.org/10.5281/zenodo.25539533) |

## Cite

```bibtex
@misc{jung25539532,
  author = {Jung, Henry Chan},
  title = {Exact Nonadecic Closure Modulo 3^(61): Complete Modulo-27 Support and Third-Layer Equipartition Breaking},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627789}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
