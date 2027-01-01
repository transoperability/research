# Exact spin-orbit threshold degeneracies and depressed-cubic reduction in three-planet zeroth-order resonances

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25735466](https://doi.org/10.5281/zenodo.25735466) · [All versions: 10.5281/zenodo.25638082](https://doi.org/10.5281/zenodo.25638082) · [Zenodo record](https://zenodo.org/records/25735466)

**Keywords:** three-planet resonance, tidal dissipation, spin-orbit threshold, spectral factorization, depressed cubic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior spectral analyses of the restricted circular three-planet zeroth-order resonance model assumed the non-degeneracy condition k₀ = #{j: L_(j) = 3S_(j)} = 0 so that the effective squared libration frequency ω_(eff)² remained finite. Here we drop k₀ = 0 and solve the exact spin-orbit threshold degeneracies k₀ ∈ {1, 2, 3} for arbitrary resonance vectors c = (p, −(p + q), q) and positive parameters (L_(j), S_(j), ν_(j), C_(φ) > 0), assuming distinct non-threshold relaxation rates Γ_(j) (j ∉ ℐ₀) whenever k₊ = 2 or k₋ = 2. The negative real-root count is exact in every regime; the positive real-root count is exact for k₋ = 0 and otherwise obeys the dichotomies 1 or 3 in regime (1, 1, 1), 2 or 4 in regime (0, 1, 2), and 1 or 3 in regime (0, 2, 1), both alternatives occurring for positive physical parameters (explicit rational witnesses are given in Example [ex:extra]). First, we prove that the tidal quintic factors globally as P(λ) = λ^(k₀ − 1)Q_(6 − k₀)(λ) with Q_(6 − k₀)(0) = (∑_(j ∈ ℐ₀)α_(j))∏_(j ∉ ℐ₀)Γ_(j) ≠ 0 and sgn (Q_(6 − k₀)(0)) = (−1)^(k₋), establishing that λ = 0 has exact multiplicity k₀ − 1 while every nonreal root of Q_(6 − k₀) retains Re λ > 0. Second, we classify all six threshold regimes (k₊, k₀, k₋): at k₀ = 1, k₋ = 0, the zero-pole singularity f(0⁻) = −∞ forces a third negative real root absent in the k₀ = 0 regime; at k₀ = 1, k₋ = 2, two positive real roots exist unconditionally without any ω_(eff)² > 0 threshold; at k₀ = 2, Q₄(λ) has either two negative real roots and a right-half-plane complex pair (k₋ = 0) or one negative and 1 or 3 positive real roots (k₋ = 1); and at the triple threshold k₀ = 3, Q₃(λ) = λ³ + ω_(lib)²λ + α_(tot) is a strictly increasing depressed cubic with one negative real root λ₋ < 0 and a single unstable complex pair λ_± = -λ_-/2 ± i3λ_-^2/4 + ω_lib^2. A corollary also resolves the equal-Γ boundary (Γ₁ = Γ₂ = Γ ≠ 0, k₀ = 1) without assuming distinctness. Six exact integer realizations, one per regime, and four negative controls are certified by division-free integer Sturm sequences, and the three extra-positive-pair rational witnesses are verified by exact integer sign-change brackets.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-spin-orbit-threshold-degeneracies-depressed-reproduction-1.0.2.zip |  | `385668f69766db708106a0fa4e540ca3fccfd1868044cf8090945808b3a4c298` | [Zenodo](https://zenodo.org/records/25735466/files/exact-spin-orbit-threshold-degeneracies-depressed-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-spin-orbit-threshold-degeneracies-depressed.pdf |  | `842f26ed2375f6a9f9cab8f3251c378687cb5687c8d962a52b1a46235ec7d17d` | [Zenodo](https://zenodo.org/records/25735466/files/Jung_2026_exact-spin-orbit-threshold-degeneracies-depressed.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `pos_checks=73 pos_fails=0 neg_rejected=4/4 total_fails=0 T6_Q0=4636440`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25735466](https://doi.org/10.5281/zenodo.25735466) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25693638](https://doi.org/10.5281/zenodo.25693638) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638083](https://doi.org/10.5281/zenodo.25638083) |

## Cite

```bibtex
@misc{jung25638082,
  author = {Jung, Henry Chan},
  title = {Exact spin-orbit threshold degeneracies and depressed-cubic reduction in three-planet zeroth-order resonances},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25735466}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
