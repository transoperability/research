# Exact stability bounds for translated anisotropic Gaussian FTPL

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25866007](https://doi.org/10.5281/zenodo.25866007) · [All versions: 10.5281/zenodo.25866006](https://doi.org/10.5281/zenodo.25866006) · [Zenodo record](https://zenodo.org/records/25866007)

**Keywords:** Follow-the-Perturbed-Leader, anisotropic Gaussian noise, Shift-NCC, circumcenter, m-set, odd matchings, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT, $m$-set

## Abstract

We study translation-invariant stability bounds for anisotropic Gaussian Follow-the-Perturbed-Leader (FTPL), building on Negrea, Terenin, and Farina (arXiv:2612.49037v1). Shifting the action set 𝒱 ↦ 𝒱 − c preserves linear FTPL while replacing the normal-cone condition (NCC) with Shift-NCC ⟨Σ(x − c), x − v⟩ ≥ 0. On the nested-support failure {0, e₁, e₁ + e₂} with positive equicorrelated noise Σ_(ρ), the Σ_(ρ)-circumcenter restores strict Shift-NCC and achieves exact uniform stability L^(*) = 2 for all ρ ∈ [0, 1) on [0, 1]². On the hypercube {0, 1}^(d), the center shift c=(1)/(2)1 restores Shift-NCC across the SPD interior ρ ∈ (−1/(d − 1), 1/(d − 1)] and extends continuously to the singular PSD boundary ρ = −1/(d − 1), while the pointwise maximum equals (1)/(2)|z|_1+(1)/(2)∑_i z_i (same Gaussian expectation as (1)/(2)|z|_1). On [0, 1]^(d) with MSet(d, m) and Σ = I, midpoint θ-tuning yields the exact value L = min (m, d − m)/2, yet Theorem 1 paired with any equicorrelated Σ_(ρ) and translation c still incurs an Ω(m²) centered-variance barrier when 1 ≤ m ≤ d/2. Midpoint tuning gives the bound 1/2 for equicardinal payoff-bounded rewards, half the side-length bound for m-sets with equal sides, and (1 + εm)/2 for odd matchings. All finite rational checks are verified in exact-integer Python; an ISO C99 port and a Lean 4 file are included in the archive and were not compiled for this release.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-stability-bounds-translated-anisotropic-gaussian.pdf](Jung_2026_exact-stability-bounds-translated-anisotropic-gaussian.pdf) | 123,672 | `c378c759b8af4c652b3a7d3548f41baa00b89802950b11b8ff62c43d4d7da80f` | [Zenodo](https://zenodo.org/records/25866007/files/Jung_2026_exact-stability-bounds-translated-anisotropic-gaussian.pdf?download=1) |
| exact-stability-bounds-translated-anisotropic-gaussian-reproduction-1.0.0.zip | 146,760 | `27ab2db1661c1327e802543515cb3ccbf4eb700f57224329dcf8efeeabbba6ab` | [Zenodo](https://zenodo.org/records/25866007/files/exact-stability-bounds-translated-anisotropic-gaussian-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `negrea_2612_49037_anisotropic_ftpl_formal.lean`, `paper.tex`, `verify_negrea_2612_49037_anisotropic_ftpl.c`, `verify_negrea_2612_49037_anisotropic_ftpl.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `negrea_2612_49037_anisotropic_ftpl_formal.lean`: `'Negrea261249037AnisotropicFTPL.thm_22_simplex_circumcenter_equal_norms' depends on axioms: [propext, Quot.sound]`
- `verify_negrea_2612_49037_anisotropic_ftpl.c` (-O0, -O3): `ALL_CHECKS_PASSED_ANISOTROPIC_FTPL`
- `verify_negrea_2612_49037_anisotropic_ftpl.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_ANISOTROPIC_FTPL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25866007](https://doi.org/10.5281/zenodo.25866007) |

## Cite

```bibtex
@misc{jung25866006,
  author = {Jung, Henry Chan},
  title = {Exact stability bounds for translated anisotropic Gaussian FTPL},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25866007}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
