# Exact Icosic Closure and the B = 3^(13) Quadratic Ceiling Modulo 3^(63)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25778119](https://doi.org/10.5281/zenodo.25778119) · [All versions: 10.5281/zenodo.25539261](https://doi.org/10.5281/zenodo.25539261) · [Zenodo record](https://zenodo.org/records/25778119)

**Keywords:** 3-adic expansion, Catalan numbers, harmonic sums, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

We establish the second-level exact closure of the icosic (m = 20) expansion for the 3-adic generating series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) = γ(σ)(1 + 54u)^(1/2) modulo3⁶³ = 1144561273430837494885949696427, where γ(σ) = (1 + σ/2)^(1/2) and q_(k) = ((T_(k)/27) ⋅ 2⁻¹) mod 3^(h − 3) at precision 3^(h). At h = 63 (M_(D) = 3⁶⁰), the icosic coefficient satisfiesc₂₀ ≡ 37681029577969958679372829512 = 8 ⋅ 3⁵⁸ (mod 3⁶⁰) (v₃ = 58, u₃ = 2, u₉ = 8; exact rational u₂₇ = 26, not determined modulo 3⁶⁰), lifting its 3-adic unit digit from 2 to 8 ≡ −1 (mod 9) while c₂₁ ≡ c₂₂ ≡ c₂₃ ≡ 0 (mod 3⁶⁰). Across 0 ≤ k < 120, the icosic truncation achieves 0/120 mismatches, whereas the nonadecic-only truncation leaves 65/120 mismatches (first at k = 40, mod-3 split (23, 23, 19)), decomposing cleanly into the 42 core terms at v₃ = 58 and 23 lift terms at v₃ = 59. Modulo 9, the polynomial Q₉(σ)²⁰ has 38 nonzero terms on [40, 81] with four interior zeros {48, 54, 56, 64}, splitting into 25 unit terms (5, 10, 10) and 13 multiples of 3 (7, 3, 3). Finally, we certify the exact quadratic ceiling of the shifted-factorial block B = 3¹³ modulo 3⁶⁶: BS₁ − B²e₂ ≡ 2 ⋅ 3⁶⁴ (mod 3⁶⁶) and P_(B)^(direct) − P_(B)^(quad) ≡ 2 ⋅ 3⁶⁵ (mod 3⁶⁶), so P_(B)^(quad) agrees with P_(B)^(direct) modulo 3⁶⁵ and first differs at valuation 65 modulo 3⁶⁶, and we record the m = 122 base block and twin repunit tower transition across 48 ≤ m ≤ 51.

Open question. At the next precision level h = 64 (M_(D) = 3⁶¹, where c₂₀/3⁵⁸ lifts to unit u₂₇ = 26, c₂₁ has v₃ = 61, u₂₇ = 25, c₂₂ has v₃ = 64, u₂₇ = 16, c₂₃ has v₃ = 67, u₂₇ = 10, and the preview polynomial Q₂₇(σ)²⁰ mod 27 has 42 nonzero terms on [40, 82] with valuation counts (25, 13, 4)), does the single interior zero {48} close at v₃ = 2 or persist?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-icosic-closure-b-3-13.pdf |  | `ada4c7b1a6ae9d67206215f66721ecc0468036d1e9e6fd25467b804ec79a9e10` | [Zenodo](https://zenodo.org/records/25778119/files/Jung_2026_exact-icosic-closure-b-3-13.pdf?download=1) |
| exact-icosic-closure-b-3-13-reproduction-1.0.2.zip |  | `770998cd17c021e8dffbff73c47d5016d1974bc180e62ddd9eab6a582f58c0f8` | [Zenodo](https://zenodo.org/records/25778119/files/exact-icosic-closure-b-3-13-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod1144561273430837494885949696427_icosic.py` (-ISB, -ISBO): `passed=78 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25778119](https://doi.org/10.5281/zenodo.25778119) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619361](https://doi.org/10.5281/zenodo.25619361) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25539262](https://doi.org/10.5281/zenodo.25539262) |

## Cite

```bibtex
@misc{jung25539261,
  author = {Jung, Henry Chan},
  title = {Exact Icosic Closure and the B = 3^(13) Quadratic Ceiling Modulo 3^(63)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25778119}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
