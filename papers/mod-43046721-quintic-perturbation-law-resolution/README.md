# Mod-43046721 Quintic Perturbation Law and Resolution of v3(y100969)=15

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25416611](https://doi.org/10.5281/zenodo.25416611) · [All versions: 10.5281/zenodo.25416610](https://doi.org/10.5281/zenodo.25416610) · [Zenodo record](https://zenodo.org/records/25416611)

**Keywords:** 3-adic valuation, quintic perturbation, Granville-Lucas, Hensel lifting, Luce mixtures, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the 3-adic perturbation theory of the odd-cycle Luce-mixture Laurent tower from modulus 3¹⁵ = 14,348,907 to modulus 3¹⁶ = 43,046,721. At precision 3¹⁶, the binomial expansion of (1 + 54Q(σ)/γ(σ)²)^(1/2) activates its first quintic term, +2 ⋅ 3¹⁵Q₃(σ)⁵γ(σ)⁻⁹. Against direct Hensel extraction over 0 ≤ k < 120, the quintic law agrees with 0/120 mismatches, whereas omitting the quintic term causes 47/120 mismatches (first at k = 10). We then establish a one-line excess-5 quintic cancellation theorem: because γ(σ)⁻⁹ ≡ (1 − σ⁹)^(−1/2) (mod 3) is supported strictly on multiples of 9 while supp (Q₃⁵) mod 9 = {0, 1, 2, 3, 4, 6, 8} omits 7, the quintic contribution t₅(9r + 7) = [σ^(9r + 7)](Q₃⁵γ⁻⁹) ≡ 0 (mod 3) vanishes identically for all r ≥ 0 (verified for 0 ≤ r < 200). Finally, using checkpointed unit-factorial Granville–Lucas evaluation with lifted inverse-power helpers γ⁻⁵ mod 3⁷, γ⁻⁷ mod 3⁴, and γ⁻⁹ mod 3, we resolve all 21 blocks left unresolved at 3¹⁵ in 0 ≤ t ≤ 27 at exact valuation v₃ = 15: all 13 blocks of the d₃ = 1 branch (q^(′) = 81t + 46), including the headline index q^(′) = 46 (k = 100,969, where y_(100,969) ≡ 2 ⋅ 14,348,907 (mod 43,046,721)), and all 8 blocks of the d₃ = 2, s = 9t + 5 sub-branch (q^(′) = 243t + 154, reaching k = 14,154,631). All 50/50 checks are reproduced by a read-only exact-arithmetic verifier in 2.80 s.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mod-43046721-quintic-perturbation-law-resolution-reproduction-1.0.0.zip |  | `fdc1cba90abd4f0e63e61437243ccb3d948951206fe9cb02d9be5b906110a555` | [Zenodo](https://zenodo.org/records/25416611/files/mod-43046721-quintic-perturbation-law-resolution-reproduction-1.0.0.zip?download=1) |
| Jung_2026_mod-43046721-quintic-perturbation-law-resolution.pdf |  | `91683214ce828db38ef7f18b55c8b369bb2d2416a41dfd770d70b3268ef29ca7` | [Zenodo](https://zenodo.org/records/25416611/files/Jung_2026_mod-43046721-quintic-perturbation-law-resolution.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod43046721_quintic.py` (-ISB, -ISBO): `TOTAL: 50/50 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25416611](https://doi.org/10.5281/zenodo.25416611) |

## Cite

```bibtex
@misc{jung25416610,
  author = {Jung, Henry Chan},
  title = {Mod-43046721 Quintic Perturbation Law and Resolution of v3(y100969)=15},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25416611}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
