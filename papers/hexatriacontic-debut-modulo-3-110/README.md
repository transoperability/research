# The Hexatriacontic Layer Modulo 3 to the 110

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25618730](https://doi.org/10.5281/zenodo.25618730) · [All versions: 10.5281/zenodo.25541010](https://doi.org/10.5281/zenodo.25541010) · [Zenodo record](https://zenodo.org/records/25618730)

**Keywords:** 3-adic congruences, Bernoulli numbers, Catalan numbers, Hensel lifting, multiple harmonic sums, Frobenius collapse, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We advance the exact 3-adic Bernoulli–Catalan tower to the modulus M_(Y) = 3¹¹⁰ (with difference modulus M_(D) = 3¹⁰⁷ = M_(Y)/27) on the finite computed range 0 ≤ k ≤ 119. Using classical tools from p-adic analysis (multiple harmonic sums and Wolstenholme-type congruences for primes p ≥ 5 as background motivation alongside Legendre’s formula for Catalan valuations), we establish four exact results at this level: (1) following the defect-free ceiling of B₂₂ at 3¹⁰⁹, we promote the block-lifting engine to B₂₃ = 3²³ = 94143178827, verifying d₂₃ ≡ 0 (mod 3¹¹⁴) and d₂₃ ≡ 2 ⋅ 3¹¹⁴ (mod 3¹¹⁵) (v₃(d₂₃) = 114 = 5 ⋅ 23 − 1), providing five defect-free levels (3¹¹⁰ through 3¹¹⁴) before promotion to B₂₄ at 3¹¹⁵; (2) with the exact signed Catalan expansion coefficient c_(m) ≡ (−1)^(m − 1)C_(m − 1)3^(3m − 3)/2^(m − 1) (mod M_(D)), the hexatriacontic layer m = 36 has valuation v₃(c₃₆) = 105 and unit residue 7 (mod 9), so inside M_(D) = 3¹⁰⁷ it resolves modulo 9 (Q₉(σ)³⁶, 10/48 nonzero entries on [72,119], split (10, 0, 0), v₃ counts {0: 6, 1: 4}), while its modulo-3 Frobenius-9th collapse Q₃(σ)³⁶ (6/48 entries at k ≡ 0 (mod 9), exact shift-27 doubling a_(k + 27) ≡ 2a_(k) (mod 3)) already debuted one level below at M_(D) = 3¹⁰⁶; (3) at m = 35, v₃(c₃₅) = 103 (u₈₁ = 43) gives effective modulus exactly 81, so Q₈₁(σ)³⁵ closes the twin gap {77, 96} via {(77, 27), (96, 54)} directly inside M_(D) = 3¹⁰⁷ to achieve 50/50 (split (16, 17, 17)) and octuple support closure 456/456 across m = 28, …, 35, while the M_(D) = 3¹⁰⁷ truncations yield 50/120 at m_(max) = 34, 10/120 at m_(max) = 35, and 0/120 at m_(max) = 36; and (4) the boundary terms satisfy T₁₁₀ ≡ 3¹⁰⁹ (mod 3¹¹⁰), q₁₁₀ ≡ 2 ⋅ 3¹⁰⁶ (mod 3¹⁰⁷), and T₁₁₁ ≡ q₁₁₁ ≡ 0 forced by the 3^(k − 1) factor. All numerical assertions are certified by a standalone, read-only pure-Python verifier passing 82/82 exact checks under dual-mode execution with zero-byte output difference.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_hexatriacontic-debut-modulo-3-110.pdf |  | `69b53dbb70a995bb069f46e3821ec442e12cba6483c13225905dfeb1fec5e710` | [Zenodo](https://zenodo.org/records/25618730/files/Jung_2026_hexatriacontic-debut-modulo-3-110.pdf?download=1) |
| hexatriacontic-debut-modulo-3-110-reproduction-1.0.1.zip |  | `9eb5de29115351a537ede47ae9305cd9c1538d240253d3bfc9fc8d9d886f9c9b` | [Zenodo](https://zenodo.org/records/25618730/files/hexatriacontic-debut-modulo-3-110-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618730](https://doi.org/10.5281/zenodo.25618730) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541011](https://doi.org/10.5281/zenodo.25541011) |

## Cite

```bibtex
@misc{jung25541010,
  author = {Jung, Henry Chan},
  title = {The Hexatriacontic Layer Modulo 3 to the 110},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618730}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
