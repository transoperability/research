# Mod-9 Nonic Lift at Modulo 329

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25427208](https://doi.org/10.5281/zenodo.25427208) · [All versions: 10.5281/zenodo.25427207](https://doi.org/10.5281/zenodo.25427207) · [Zenodo record](https://zenodo.org/records/25427208)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, mod-9 nonic lift, mod-9 nonic lift at modulo 329, luce-mixture trisecant curve, p-adic valuation, modular arithmetic

## Abstract

We advance the three-level pure-nonic window 3²⁸–3³⁰ for the generating series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) from modulo 3²⁸ to modulo 3²⁹ = 68,630,377,364,883 (delta modulus 3²⁶ = 2,541,865,828,329). Because v₃(C(1/2, 9)54⁹) = 27 and v₃(C(1/2, 10)54¹⁰) = 30, the nonic multiplier c₉ = 2 ⋅ 3²⁴ = 564,859,072,962 (mod 3²⁶) now governs the m = 9 term modulo 9 while c₁₀ ≡ c₁₁ ≡ 0 (mod 3²⁶). Exact Hensel extraction triggers the first activation of T₂₉ = 1 ⋅ 3²⁸ = 22,876,792,454,961 (q₂₉ = 1,694,577,218,886 = 2 ⋅ 3²⁵), while T₃₀, T₃₁, T₃₂ ≡ 0 (mod 3²⁹). Lifting Q₃(σ)⁹ to ℤ/9ℤ[ [σ] ] yields exactly five nonzero terms, Q₉(σ)⁹ ≡ σ¹⁸ + 6σ²¹ + 5σ²⁷ + 6σ³³ + 8σ³⁶ (mod 9), reducing modulo 3 to the previous three-term Frobenius collapse. Because every shift is divisible by 3, exact three-way residue symmetry persists modulo 9: omitting m = 9 produces exactly 87 mismatches in 0 ≤ k < 120 (earliest at k = 18), split evenly as 29/40 (17 unit-mod-3 plus 12 divisible-by-3-only) in each residue class k ≡ 0, 1, 2 (mod 3). For block size B = 3¹⁰ = 59,049, exact valuations v₃(BS₁) = 10 + 19 = 29 and v₃(B²e₂(B)) = 20 + 9 = 29 confirm that P_(B)(rB) ≡ P_(B)(0) (mod 3²⁹) still holds for one final modulus. We lift base block m = 122 and extend the twin repunit tower through m = 17: level m = 14 restores (2, 14) (mod 27), level m = 15 splits into 7 ⋅ 3²⁷ versus 4 ⋅ 3²⁷, level m = 16 re-converges identically at 2 ⋅ 3²⁸ = 45,753,584,909,922, and level m = 17 vanishes modulo 3²⁹. All 61 exact checks pass in a read-only pure standard-library verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mod-9-nonic-lift-at-modulo.pdf |  | `4e1a9fdb895ea3d734423f3e4ccb622a2267254032d170d69222f3b6e7d64271` | [Zenodo](https://zenodo.org/records/25427208/files/Jung_2026_mod-9-nonic-lift-at-modulo.pdf?download=1) |
| mod-9-nonic-lift-at-modulo-reproduction-1.0.0.zip |  | `07e1554573e97434e1de73370a0c3448db0b0753abd851cdd6dedfdded17c419` | [Zenodo](https://zenodo.org/records/25427208/files/mod-9-nonic-lift-at-modulo-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod68630377364883_nonic.py` (-ISB, -ISBO): `SUMMARY: 61/61 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25427208](https://doi.org/10.5281/zenodo.25427208) |

## Cite

```bibtex
@misc{jung25427207,
  author = {Jung, Henry Chan},
  title = {Mod-9 Nonic Lift at Modulo 329},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25427208}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
