# Exact All-Order Integrability Obstruction and the Stiff-EoS Case kappa = 1 for Resistive Electromagnetic Fields on a Bjorken Background

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25756164](https://doi.org/10.5281/zenodo.25756164) · [All versions: 10.5281/zenodo.25580241](https://doi.org/10.5281/zenodo.25580241) · [Zenodo record](https://zenodo.org/records/25756164)

**Keywords:** resistive magnetohydrodynamics, Bjorken expansion, Milne coordinates, stiff equation of state, integrability obstruction, Abel Wronskian, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

Haddadi Moghaddam (arXiv:2612.28546v2, using v2 equation numbering throughout) analyzed resistive magnetohydrodynamics on a Bjorken background in Milne coordinates with equation of state P = κϵ, proving in Proposition 1 that for κ ≠ 1 and positive c ∈ C³ the integrability condition I₁ = 0 holds on an open τ-interval only for constant rapidity profile c (from the u and u² coefficients of Eq. (6), which is expanded there through u³). We complete the omitted case κ = 1 and record two further exact consequences. First, starting directly from Eqs. (1)–(3), we derive and state explicitly the exact all-order closed form τI₁ = R_(even) + R_(odd)/G³ with G = √(1 + W^2 u^2), which agrees with Eq. (6) through u³ and has vanishing u⁴ and u⁶ terms. Second, we resolve the stiff-equation-of-state case κ = 1 omitted by Proposition 1 (a formal limit of the ansatz, as the source paper fixes κ = 1/3): although I₁ ≡ 0 holds for all u in an open interval on the non-constant family c(η) = c₀exp (Ae^(±η)) (c₀ > 0, A ∈ ℝ), the companion integrability condition I₀ does not vanish identically there, so Proposition 1’s conclusion—only constant c satisfies both conditions on an open (τ, η) domain—extends to κ = 1 as well. Third, we record the exact integer-mode solutions b₊(x) = x^(−m)P_(m)(x) and b₋(x) = e^(−x)x^(−m)Q_(m − 1)(x) of reduced Eq. (8) together with the closed-form Abel Wronskian constant C_(m) = (−1)^(m − 1)m⁻¹(m!/(2m − 1)!)² (every m ≥ 1; checked exactly for m ≤ 12), the a = 1 Cauchy–Euler breakdown of the rescaling Eq. (15), and the elementary acoustic threshold q_(crit)² = (1 − κ)²/(4κ) following from Eq. (18) (linear-only scope; late-time attractor requires τ ≫ 1/σ = 1000/23 fm ≈ 43.5 fm, beyond typical QGP lifetimes).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_resistive-bjorken-kappa1.pdf |  | `e05664904323c93209581997d81cad7e92b6e1113c4aea40585257364b79dae9` | [Zenodo](https://zenodo.org/records/25756164/files/Jung_2026_resistive-bjorken-kappa1.pdf?download=1) |
| resistive-bjorken-kappa1-reproduction-1.0.2.zip |  | `b41674b1bd3c805b0d0bdcd2712d510a1690571a45b3cbf1ff5f61acef6419b0` | [Zenodo](https://zenodo.org/records/25756164/files/resistive-bjorken-kappa1-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ResistiveBjorken.lean`: `'ResistiveBjorken.thm3_thm4_conductivity_scaling_and_acoustic_threshold' depends on axioms: [propext, Quot.sound]`
- `replay_resistive_bjorken.c` (-O0, -O3): `OVERALL=PASS`
- `check_independent_resistive_bjorken.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `verify_resistive_bjorken_a.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS`
- `verify_resistive_bjorken_b.py` (-ISB, -ISBO): `CANONICAL_DIGEST: d619d0a7679ae07a61a9faf35b7823d96bd87a638c4b2a57f24cee3732955ab7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25756164](https://doi.org/10.5281/zenodo.25756164) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615049](https://doi.org/10.5281/zenodo.25615049) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25580242](https://doi.org/10.5281/zenodo.25580242) |

## Cite

```bibtex
@misc{jung25580241,
  author = {Jung, Henry Chan},
  title = {Exact All-Order Integrability Obstruction and the Stiff-EoS Case kappa = 1 for Resistive Electromagnetic Fields on a Bjorken Background},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25756164}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
