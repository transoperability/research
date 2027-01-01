# Cubic Splitting, Heptagonal Norms cos(pi/7), and the Three-Coset Barrier in Bilateral Walsh Submatrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25311885](https://doi.org/10.5281/zenodo.25311885) · [All versions: 10.5281/zenodo.25311884](https://doi.org/10.5281/zenodo.25311884) · [Zenodo record](https://zenodo.org/records/25311885)

**Keywords:** Walsh submatrices, cubic splitting, heptagonal norm, bilateral coset unions, quantum uncertainty, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-projection uncertainty framework for binary Walsh matrices W_(x, y) = 2^(−n/2)(−1)^(x ⋅ y) over 𝔽₂^(n), prior studies on affine coset unions (Concept DOI 10.5281/zenodo.24902505) established power-of-two spectra for single subgroup pairs (U, V), rational square-root spectra for unilateral multi-subgroup unions, and quadratic irrational splitting ((π/12)(√(3))) for bilateral two-coset unions on 𝔽₂³. Here we resolve what happens when we relax the two-coset (k = ℓ = 2) and exact-coset restrictions. First, by exhaustive exact classification of all 84^2=4,900 four-element pairs (A, B) in 𝔽₂³, we prove a quadratic barrier: 8 M_(A, B)M_(A, B)^(*) realizes exactly five characteristic polynomials, every one splitting over ℚ into linear and quadratic factors with norms in {1, cos (π/12), cos (π/8), cos (π/4)}. Second, passing to bilateral three-coset unions (k = ℓ = 3) in 𝔽₂⁴, the pair A = ⟨e₁⟩ ⊔ (e₃ + ⟨e₂⟩) ⊔ (e₄ + ⟨e₁ + e₂ + e₃⟩) and B = ⟨e₁⟩ ⊔ (e₂ + ⟨e₃⟩) ⊔ (e₄ + ⟨e₃⟩) breaks the quadratic barrier: 16 M_(A, B)M_(A, B)^(*) has characteristic polynomial (λ − 4)(λ² − 12λ + 16)(λ³ − 20λ² + 96λ − 64), giving the exact six-angle singular spectrum {cos (π/7), cos (π/5), cos (2π/7), cos (π/3), cos (2π/5), cos (3π/7)} and operator norm ∥M_(A, B)∥ = cos (π/7) in the irreducible cubic field ℚ(cos (2π/7))⁺ (discriminant 49). Third, we show that one-point puncturing of the 𝔽₂³ star witness either collapses the norm to 1/√(2) or shifts it to cos (π/8), while tensor lifting preserves the heptagonal spectrum in 𝔽₂^(4 + r) for all r ≥ 0. All identities are verified in pure integer arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_cubic-splitting-heptagonal-norms-cos-pi.pdf](Jung_2026_cubic-splitting-heptagonal-norms-cos-pi.pdf) | 119,369 | `940c546b06aa3d3ce05a7258ae7541f56958f0fcb1b03bb82b1ffeae34ae5c91` | [Zenodo](https://zenodo.org/records/25311885/files/Jung_2026_cubic-splitting-heptagonal-norms-cos-pi.pdf?download=1) |
| cubic-splitting-heptagonal-norms-cos-pi-reproduction-1.0.0.zip | 125,435 | `ec9172747428d08ae55515575d2667c93b1b899265b63bf02b5ec103741a1073` | [Zenodo](https://zenodo.org/records/25311885/files/cubic-splitting-heptagonal-norms-cos-pi-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `WALSH_CUBIC_PASS ast_5zero=PASS f2_3_classes=5 cub_disc=49 pos_ctrl=3 neg_ctrl=3 sharpness=2 script_sha16=e73118e73ef3fe`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25311885](https://doi.org/10.5281/zenodo.25311885) |

## Cite

```bibtex
@misc{jung25311884,
  author = {Jung, Henry Chan},
  title = {Cubic Splitting, Heptagonal Norms cos(pi/7), and the Three-Coset Barrier in Bilateral Walsh Submatrices},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25311885}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
