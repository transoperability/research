# Exact spin-orbit threshold degeneracies and depressed-cubic reduction in three-planet zeroth-order resonances

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25638083](https://doi.org/10.5281/zenodo.25638083) · [All versions: 10.5281/zenodo.25638082](https://doi.org/10.5281/zenodo.25638082) · [Zenodo record](https://zenodo.org/records/25638083)

**Keywords:** three-planet resonance, tidal dissipation, spin-orbit threshold, spectral factorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior spectral analyses of the restricted circular three-planet zeroth-order resonance model assumed the non-degeneracy condition k₀ = #{j: L_(j) = 3S_(j)} = 0 so that the effective squared libration frequency ω_(eff)² remained finite. Here we drop k₀ = 0 and solve the complete family of exact spin-orbit threshold degeneracies k₀ ∈ {1, 2, 3} for arbitrary resonance vectors c = (p, −(p + q), q) and positive parameters (L_(j), S_(j), ν_(j), C_(φ) > 0). First, we prove that the tidal quintic factors globally as P(λ) = λ^(k₀ − 1)Q_(6 − k₀)(λ) with Q_(6 − k₀)(0) = (∑_(j ∈ ℐ₀)α_(j))∏_(j ∉ ℐ₀)Γ_(j) ≠ 0 and sgn (Q_(6 − k₀)(0)) = (−1)^(k₋), establishing that λ = 0 has exact multiplicity k₀ − 1 while every nonreal root of Q_(6 − k₀) retains Re λ > 0. Second, we classify all six threshold regimes (k₊, k₀, k₋): at k₀ = 1, k₋ = 0, the zero-pole singularity f(0⁻) = −∞ forces a third negative real root absent in the k₀ = 0 regime; at k₀ = 1, k₋ = 2, two positive real roots exist unconditionally without any ω_(eff)² > 0 threshold; at k₀ = 2, Q₄(λ) has either two negative real roots and a right-half-plane complex pair (k₋ = 0) or one negative and at least one positive real root (k₋ = 1); and at the triple threshold k₀ = 3, Q₃(λ) = λ³ + ω_(lib)²λ + α_(tot) is a strictly increasing depressed cubic with one negative real root λ₋ < 0 and a single unstable complex pair λ_± = -λ_-/2 ± i3λ_-^2/4 + ω_lib^2. All six regimes and four negative controls are certified by division-free integer Sturm sequences.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-spin-orbit-threshold-degeneracies-depressed-reproduction-1.0.0.zip | 100,406 | `c4a43fac08b85633a035cd5d569aaa7cd2802979133da54b8fe6181f915567b1` | [Zenodo](https://zenodo.org/records/25638083/files/exact-spin-orbit-threshold-degeneracies-depressed-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-spin-orbit-threshold-degeneracies-depressed.pdf](Jung_2026_exact-spin-orbit-threshold-degeneracies-depressed.pdf) | 90,778 | `2c07b5b564518b5f1eccd1b32c1c23976a5c2f3c4e4793428751d1ebb0799ba7` | [Zenodo](https://zenodo.org/records/25638083/files/Jung_2026_exact-spin-orbit-threshold-degeneracies-depressed.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `pos_checks=48 pos_fails=0 neg_rejected=4/4 total_fails=0 T6_Q0=4636440`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638083](https://doi.org/10.5281/zenodo.25638083) |

## Cite

```bibtex
@misc{jung25638082,
  author = {Jung, Henry Chan},
  title = {Exact spin-orbit threshold degeneracies and depressed-cubic reduction in three-planet zeroth-order resonances},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25638083}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
