# Mod-4782969 Lifted Quartic Perturbation Law, Cracking of the d3=1 Branch, and the Eight-Level Excess-5 Valuation Cascade

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25413683](https://doi.org/10.5281/zenodo.25413683) · [All versions: 10.5281/zenodo.25413681](https://doi.org/10.5281/zenodo.25413681) · [Zenodo record](https://zenodo.org/records/25413683)

**Keywords:** Luce mixtures, Laurent tower, 3-adic valuation, Hensel lifting, Granville-Lucas theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the 3-adic perturbation analysis of the odd-cycle Luce-mixture Laurent tower series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulus 3¹³ = 1594323 to modulus 3¹⁴ = 4782969, sitting directly beneath the quintic barrier at 3¹⁵. Exact rational Hensel extraction through k = 17 reveals that S₁₃ and S₁₄ both activate simultaneously (T₁₃ ≡ 1594323 and T₁₄ ≡ 3188646 (mod 4782969), v₃ = 13), while T₁₅, T₁₆, T₁₇ vanish modulo 4782969 (v₃ = 14, 16, 18). The quartic perturbation coefficient lifts from +2 ⋅ 19683 (mod 3) to +5 ⋅ 19683 (mod 9), yielding 0/120 mismatches against direct Hensel extraction; retaining the mod-3 coefficient 2 produces 35/120 mismatches (first at k = 8). Fast Granville–Lucas evaluation then cracks the five-time-vanishing d₃ = 1 branch for the first time: along q^(′) = 81t + 46 (0 ≤ t < 18, reaching k = 3112468), blocks satisfy y_(3m + 1) ≡ 1594323 b_(⌊t/9⌋)1_(t mod 9 ∈ {1, 2, 3}) (mod 4782969), resolving v₃(y₂₇₈₁₁₆) = v₃(y₄₅₅₂₆₃) = v₃(y₆₃₂₄₁₀) = 13 while leaving q^(′) = 46 (k = 100969) unresolved at v₃ ≥ 14. On d₃ = 2, the remaining sub-branches q^(′) = 243t + 154 and q^(′) = 243t + 235 (t ≢ 0 (mod 3), up to k = 9548809) split into v₃ = 13 precisely when t mod 9 ∈ {1, 2}, extending the excess-5 valuation cascade to eight levels.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mod-4782969-lifted-quartic-perturbation-law-reproduction-1.0.0.zip |  | `60fc97422da0f656a1a09fcb9ba667c146a6b778d53cb0bcc4bfacf83822edda` | [Zenodo](https://zenodo.org/records/25413683/files/mod-4782969-lifted-quartic-perturbation-law-reproduction-1.0.0.zip?download=1) |
| Jung_2026_mod-4782969-lifted-quartic-perturbation-law.pdf |  | `6ffb6d14dc8f22663c5ab75a1ca9f710f82030ba3278b351939f5c2f2da52de0` | [Zenodo](https://zenodo.org/records/25413683/files/Jung_2026_mod-4782969-lifted-quartic-perturbation-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod4782969_quartic.py` (-ISB, -ISBO): `TOTAL: 66/66 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25413683](https://doi.org/10.5281/zenodo.25413683) |

## Cite

```bibtex
@misc{jung25413681,
  author = {Jung, Henry Chan},
  title = {Mod-4782969 Lifted Quartic Perturbation Law, Cracking of the d3=1 Branch, and the Eight-Level Excess-5 Valuation Cascade},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25413683}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
