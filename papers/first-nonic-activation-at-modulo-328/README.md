# First Nonic Activation at Modulo 3^28: Frobenius Collapse Q3^9, Symmetric 17/17/17 Occupancy, and Exact m=15 Re-Convergence at 3^27

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25640577](https://doi.org/10.5281/zenodo.25640577) · [All versions: 10.5281/zenodo.25426977](https://doi.org/10.5281/zenodo.25426977) · [Zenodo record](https://zenodo.org/records/25640577)

**Keywords:** 3-adic congruences, Frobenius collapse, Hensel lifting, Wolstenholme congruences, generating series, twin repunit tower, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We open the three-level pure-nonic window 3²⁸–3³⁰ for the generating series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) by lifting all exact 3-adic invariants from modulo 3²⁷ to modulo 3²⁸ = 22,876,792,454,961 (delta modulus 3²⁵ = 847,288,609,443). Because v₃(C(1/2, 9)54⁹) = 27 while v₃(C(1/2, 10)54¹⁰) = 30, modulo 3²⁸ is the first level at which the nonic (m = 9) term enters and the decic (m = 10) term remains identically zero. Exact Hensel extraction of T₂₁, …, T₃₁ triggers the first activation of T₂₈ = 2 ⋅ 3²⁷ = 15,251,194,969,974 (q₂₈ = 3²⁴ = 282,429,536,481), while T₂₇ lifts to 8 ⋅ 3²⁶ = 20,334,926,626,632 and T₂₉, …, T₃₁ ≡ 0 (mod 3²⁸). The nonic multiplier satisfies c₉ = 2 ⋅ 3²⁴ = 564,859,072,962 (mod 3²⁵) and c₁₀ ≡ c₁₁ ≡ 0 (mod 3²⁵). Because 9 = 3², the Frobenius endomorphism in 𝔽₃[ [σ] ] collapses Q₃(σ)⁹ to just three terms, Q₃(σ)⁹ ≡ σ¹⁸ + 2σ²⁷ + 2σ³⁶ (mod 3). The truncated nonic expansion matches direct Hensel inversion with 0 mismatches for 0 ≤ k < 120; omitting m = 9 produces exactly 51 mismatches (earliest at k = 18) distributed symmetrically as 17/40 in each residue class k ≡ 0, 1, 2 (mod 3). Using Wolstenholme–Granville–Lucas constancy for B = 3¹⁰ = 59,049 (BS₁ ≡ B²e₂(B) ≡ 0 (mod 3²⁸)), we lift base block m = 122 and extend the twin repunit tower through m = 16: level m = 13 restores (25, 13) (mod 27), level m = 14 splits into 2 ⋅ 3²⁶ versus 5 ⋅ 3²⁶, level m = 15 re-converges identically at 1 ⋅ 3²⁷ = 7,625,597,484,987, and level m = 16 vanishes modulo 3²⁸. All 58 exact checks pass in a read-only pure standard-library verifier.

Open question. At modulo 3²⁹, where v₃(BS₁) = v₃(B²e₂(B)) = 29 for B = 3¹⁰ reaches its exact boundary, does P_(B)(rB) ≡ P_(B)(0) (mod 3²⁹) still hold, or does a B = 3¹¹ lift become necessary?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_first-nonic-activation-at-modulo-328.pdf |  | `35b082c7ee10e8114e412f0287882a168069c1e1187a6d9b9a06b73337d74505` | [Zenodo](https://zenodo.org/records/25640577/files/Jung_2026_first-nonic-activation-at-modulo-328.pdf?download=1) |
| first-nonic-activation-at-modulo-328-reproduction-1.0.2.zip |  | `1decee810dcdc1ca1fbf4557c267143e78ba8b15c421b790630b91db8facb6af` | [Zenodo](https://zenodo.org/records/25640577/files/first-nonic-activation-at-modulo-328-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod22876792454961_nonic.py` (-ISB, -ISBO): `ALL CHECKS PASSED: 58/58`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25640577](https://doi.org/10.5281/zenodo.25640577) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510673](https://doi.org/10.5281/zenodo.25510673) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25426978](https://doi.org/10.5281/zenodo.25426978) |

## Cite

```bibtex
@misc{jung25426977,
  author = {Jung, Henry Chan},
  title = {First Nonic Activation at Modulo 3^28: Frobenius Collapse Q3^9, Symmetric 17/17/17 Occupancy, and Exact m=15 Re-Convergence at 3^27},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25640577}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
