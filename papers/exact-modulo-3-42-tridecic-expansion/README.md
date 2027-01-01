# Exact Modulo-3^(42) Tridecic Expansion of the Hensel Branch Series: Closing the Pure-Tridecic Window

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25626265](https://doi.org/10.5281/zenodo.25626265) · [All versions: 10.5281/zenodo.25440216](https://doi.org/10.5281/zenodo.25440216) · [Zenodo record](https://zenodo.org/records/25626265)

**Keywords:** Hensel lifting, 3-adic series, Catalan numbers, Wolstenholme-type harmonic sums, B2AGI, Transoperability, Theory of Transoperability, ToT, $3$-adic series

## Abstract

We lift the exact 3-adic binomial expansion of the normalized Hensel branch series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) modulo M_(Y) = 3⁴² = 109,418,989,131,512,359,209, closing the pure-tridecic window (m = 13 resolved modulo 27). Defining S(σ) = ∑_(k ≥ 0)s_(k)σ^(k) explicitly from the quartic Hensel factorization (u² + p₀u + r₀)(u² − Pu + R) ≡ u⁴ + c₃u³ + c₂u² + c₁u + c₀ (mod M_(Y)) with ρ² ≡ R and S = (P + 2ρ)/4, we put T_(k) ≡ 3^(k − 1)s_(k) ⋅ 2⁻¹ (mod M_(Y)) and q_(k) = ((T_(k)/27) ⋅ 2⁻¹) mod 3³⁹ (after verifying 27 ∣ T_(k) for 2 ≤ k ≤ 120). Writing γ(σ) = (1 + σ/2)^(1/2), we prove that ∑_m=1^13 c_m Q(σ)^m γ(σ)^1-2m (y(σ) - γ(σ))/27 3^39 holds identically as formal power series for all k ≥ 0, since v₃(c_(m)) ≥ 39 for every m ≥ 14. The exact Catalan weight c₁₃ ≡ 1,951,230,258,860,988,573 ≡ 13 ⋅ 3³⁶ (mod 3³⁹) resolves all m = 13 terms modulo 27, while c₁₄ ≡ c₁₅ ≡ c₁₆ ≡ 0 (mod 3³⁹). Over the omission window 0 ≤ k < 120, truncating at m ≤ 12 produces 85/120 mismatches starting at k = 26, stratifying by k mod 3 as 31/25/29 (prior-record k ≡ 1 (mod 3) progression 0 → 14 → 25 across 3⁴⁰–3⁴²), whereas m ≤ 13 gives 0/120. Modulo 27, Q₂₇(σ)¹³ retains 28 contiguous terms on [26, 53] with unique multiple-of-3 term 15σ⁵³ and no multiples of 9. Using a shifted-factorial binomial evaluator at B = 3¹⁰ verified modulo 3⁴⁴, we record the base block m = 122 (k = 366,367,368) and twin repunit tower m = 25, …, 30 (m = 29 re-converging at 1 ⋅ 3⁴¹). All 80/80 checks (including four quartic residual checks, ρ² ≡ R, and (4S − P)² ≡ 4R) pass deterministically in dual-mode pure-stdlib Python with strict CLI controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-modulo-3-42-tridecic-expansion.pdf |  | `33e6a7c0a32756020daad6bf692f9c67340806522063eb7507bed41d3a7f8772` | [Zenodo](https://zenodo.org/records/25626265/files/Jung_2026_exact-modulo-3-42-tridecic-expansion.pdf?download=1) |
| exact-modulo-3-42-tridecic-expansion-reproduction-1.0.2.zip |  | `3826a5401dfab28c2ee514176d49a4432245f21b3831893c8444b5e982c90b69` | [Zenodo](https://zenodo.org/records/25626265/files/exact-modulo-3-42-tridecic-expansion-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `generate_fig.py`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod109418989131512359209_tridecic.py` (-ISB, -ISBO): `passed=80 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25626265](https://doi.org/10.5281/zenodo.25626265) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25539039](https://doi.org/10.5281/zenodo.25539039) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25440217](https://doi.org/10.5281/zenodo.25440217) |

## Cite

```bibtex
@misc{jung25440216,
  author = {Jung, Henry Chan},
  title = {Exact Modulo-3^(42) Tridecic Expansion of the Hensel Branch Series: Closing the Pure-Tridecic Window},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626265}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
