# Exact 3-adic Henicosic Closure and Three-Tier Bipartite Mod-27 Structure Modulo 3^(67)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25622270](https://doi.org/10.5281/zenodo.25622270) · [All versions: 10.5281/zenodo.25543220](https://doi.org/10.5281/zenodo.25543220) · [Zenodo record](https://zenodo.org/records/25622270)

**Keywords:** 3-adic valuation, Hensel series, Catalan numbers, Wolstenholme congruence, bipartite support, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We certify, on 0 ≤ k < 120, the exact 3-adic closure of the normalized quartic Hensel root y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) modulo M_(Y) = 3⁶⁷= 92709463147897837085761925410587, completing the third level of the henicosic window (m = 21, precision 3⁶⁷ ⁻ ⁶⁴ = 27). Setting γ(σ) = (1 + σ/2)^(1/2) and D(σ) = (y(σ) − γ(σ))/27, the henicosic truncation ∑_m=1^21 c_m Q(σ)^m γ(σ)^1-2m agrees with D(σ) modulo M_(D) = 3⁶⁴ (3433683820292512484657849089281), giving 0/120 mismatches over 0 ≤ k < 120. The coefficient c₂₁ ≡ 25 ⋅ 3⁶¹ (mod 3⁶⁴) satisfies v₃(c₂₁) = 61, u₃ = 1, u₉ = 7, and u₂₇ = 25, while c₂₂ ≡ c₂₃ ≡ c₂₄ ≡ 0 (mod 3⁶⁴) since v₃(C₂₁) = 1 gives v₃(c₂₂) = 64. Omitting m = 21 produces 74/120 mismatches on 42 ≤ k ≤ 119 with mod-3 split (24, 25, 25) across valuation tiers v₃ = 61 (54 terms, split (18, 18, 18)), v₃ = 62 (12 terms, split (4, 4, 4)), and v₃ = 63 (8 terms, split (2, 3, 3)). By direct exact expansion modulo 27, the 39-term polynomial Q₂₇(σ)²¹ preserves a strict bipartite separation across all three valuation tiers: its 15 unit terms (v₃ = 0) lie exclusively on k ∈ 3ℤ (split (15, 0, 0)), while all 10 terms with v₃ = 1 (split (0, 5, 5)) and all 14 terms with v₃ = 2 (split (0, 8, 6)) lie strictly off 3ℤ; this holds via cancellation across the full multinomial expansion rather than off-3ℤ confinement of σ⁵Q₃(σ)²⁰. Using the B = 3¹⁴ = 4782969 shifted factorial evaluator (checked here against the direct series at k ∈ {70, 85,119}), we record base-block outputs at m = 122 (y₃₆₆, y₃₆₇, y₃₆₈) and twin repunit tower evaluator outputs across 52 ≤ m ≤ 55. All core series checks (57/57 fast checks via --skip-b) pass in pure-stdlib exact integer Python with deterministic dual-mode output and CLI mutation controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-3-adic-henicosic-closure-three-reproduction-1.0.1.zip |  | `a7fcb71ecc73198d9a085a31bf265c8a48a17767ca03c6ac13543a32f4106cae` | [Zenodo](https://zenodo.org/records/25622270/files/exact-3-adic-henicosic-closure-three-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-3-adic-henicosic-closure-three.pdf |  | `48de14c456e4b6008d1c715b73bbda3dd8bdcdf3aeeb3fe29dc57dba086acc96` | [Zenodo](https://zenodo.org/records/25622270/files/Jung_2026_exact-3-adic-henicosic-closure-three.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod92709463147897837085761925410587_henicosic.py` (-ISB, -ISBO): `passed=74 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25622270](https://doi.org/10.5281/zenodo.25622270) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25543221](https://doi.org/10.5281/zenodo.25543221) |

## Cite

```bibtex
@misc{jung25543220,
  author = {Jung, Henry Chan},
  title = {Exact 3-adic Henicosic Closure and Three-Tier Bipartite Mod-27 Structure Modulo 3^(67)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622270}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
