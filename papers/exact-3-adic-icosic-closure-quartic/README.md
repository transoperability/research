# Exact 3-adic Icosic Closure of the Quartic Hensel Series Modulo 3^(64)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25702781](https://doi.org/10.5281/zenodo.25702781) · [All versions: 10.5281/zenodo.25541204](https://doi.org/10.5281/zenodo.25541204) · [Zenodo record](https://zenodo.org/records/25702781)

**Keywords:** 3-adic analysis, Catalan numbers, Hensel lifting, quartic generating series, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact 3-adic closure of the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) modulo M_(Y) = 3⁶⁴ = 3433683820292512484657849089281, completing the third and final level of the icosic window (m = 20, precision 3⁶⁴ ⁻ ⁶¹ = 27). Setting γ(σ) = (1 + σ/2)^(1/2) and D(σ) = (y(σ) − γ(σ))/27, we prove that the icosic truncation ∑_m=1^20 c_m Q(σ)^m γ(σ)^1-2m agrees with D(σ) modulo M_(D) = 3⁶¹ = 127173474825648610542883299603 as a formal series (every term with m ≥ 21 vanishes modulo M_(D)), and direct evaluation gives 0/120 mismatches over 0 ≤ k < 120. The sole new coefficient c₂₀ ≡ 26 ⋅ 3⁵⁸ (mod 3⁶¹) has v₃(c₂₀) = 58 and unit u₂₇ = 26 ≡ −1 (mod 27), while c₂₁ ≡ c₂₂ ≡ c₂₃ ≡ 0 (mod 3⁶¹) because v₃(C₂₀) = 1 gives v₃(c₂₁) = 61 (with leading unit 25 (mod 27)). Omitting the m = 20 layer yields 77/120 mismatches on 40 ≤ k ≤ 119, split (24, 26, 27) modulo 3 across valuation tiers v₃ = 58 (42 terms), v₃ = 59 (23 terms), and v₃ = 60 (12 terms). Modulo 27, the polynomial Q₂₇(σ)²⁰ has 42 nonzero terms on 40 ≤ k ≤ 82 with a single interior zero at k = 48, splitting into 25 units (v₃ = 0), 13 terms with v₃ = 1, and 4 terms with v₃ = 2 ({54, 56, 64, 82}). We also certify the exact 3-adic ceiling of the quadratic factorial shift with block size B = 3¹³ = 1594323: BS₁ − B²e₂ ≡ 11 ⋅ 3⁶⁴ (mod 3⁶⁷) and P_(B)^(direct) − P_(B)^(quad) ≡ 2 ⋅ 3⁶⁵ (mod 3⁶⁷). Thus the single-block product agrees modulo 3⁶⁵. The multi-block evaluator, however, has relative error of valuation at least 64 and in general exactly 64 (at t = 2, P^(direct) − P^(quad) ≡ 1 ⋅ 3⁶⁴ (mod 3⁶⁵)), so it is exact modulo M_(Y) = 3⁶⁴ at indices with v₃(2k − 1) = 0 and at small indices using no shifted block (such as k = 119 and k = 368), but not at large indices with v₃(2k − 1) = 1, which would require unit-factorial precision 3⁶⁵. Moving to 3⁶⁵ with the quadratic evaluator likewise requires upgrading to B = 3¹⁴; alternatively, keeping B = 3¹³ with the cubic and quartic shift terms t³B³e₃ + t⁴B⁴e₄ restores exactness modulo 3⁶⁷. Finally, we evaluate the base block m = 122 (y₃₆₆, y₃₆₇, y₃₆₈) and track the twin repunit tower through 49 ≤ m ≤ 52, where m = 50 splits, m = 51 coincides at 3⁶³, and m = 52 vanishes modulo 3⁶⁴. All claims are verified in full by a standalone pure-Python exact rational script (84/84 checks, dual-mode deterministic, built-in mutation and fast sub-block evaluation modes). Keywords: 3-adic analysis, Catalan numbers, Hensel lifting, quartic generating series, B2AGI, Transoperability, Theory of Transoperability, ToT.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-3-adic-icosic-closure-quartic-reproduction-1.0.4.zip |  | `0f50b90bc8754e1f7d312000f0f146c4203ba1b214ae23eb190d4f9bc9cbd1a0` | [Zenodo](https://zenodo.org/records/25702781/files/exact-3-adic-icosic-closure-quartic-reproduction-1.0.4.zip?download=1) |
| Jung_2026_exact-3-adic-icosic-closure-quartic.pdf |  | `f16d6c9931d93f753ed3cd1c2bad57f6799d1b0ae40a239fd1a7f05f7f7be75f` | [Zenodo](https://zenodo.org/records/25702781/files/Jung_2026_exact-3-adic-icosic-closure-quartic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod3433683820292512484657849089281_icosic.py` (-ISB, -ISBO): `passed=84 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25702781](https://doi.org/10.5281/zenodo.25702781) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25682289](https://doi.org/10.5281/zenodo.25682289) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669482](https://doi.org/10.5281/zenodo.25669482) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615578](https://doi.org/10.5281/zenodo.25615578) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541205](https://doi.org/10.5281/zenodo.25541205) |

## Cite

```bibtex
@misc{jung25541204,
  author = {Jung, Henry Chan},
  title = {Exact 3-adic Icosic Closure of the Quartic Hensel Series Modulo 3^(64)},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25702781}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
