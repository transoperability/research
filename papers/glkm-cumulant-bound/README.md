# A Sharp Lower Bound on Excess Kurtosis for Impulse Injections, with a Diluted Bound for Gaussian Injections, in the Generalized Lumped Kinetic Model of Linear Chromatography

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25622637](https://doi.org/10.5281/zenodo.25622637) · [All versions: 10.5281/zenodo.25615482](https://doi.org/10.5281/zenodo.25615482) · [Zenodo record](https://zenodo.org/records/25622637)

**Keywords:** linear chromatography, generalized lumped kinetic model, cumulants, excess kurtosis, skewness, Hankel determinant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the generalized lumped kinetic model (GLKM) of linear chromatography with positive axial dispersion parameter ε = Pe⁻¹ > 0, Sánchez (arXiv:2612.27746v1, 2026) derives an exact time-domain solution and the cumulant-generating function (PDF Eqs. 2–5), but does not report explicit skewness, excess kurtosis, or a relation between them. Restricting strictly to impulse injections for the sharpened bound (Gaussian injections are treated(c) with a dilution factor), we establish the exact algebraic identity s₂(3κ₄κ₂ − 4κ₃² − 36ε²κ₁²κ₂²) = 144[Ah + εB²], where s_(n) = [z^(n)]S, A = s₂ + εs₁², h = s₂s₄ − s₃², and B = s₁s₃ − s₂A. This yields the sharpened skewness–kurtosis bound γ_2 ≥ (4)/(3)γ_1^2 + 12ε^2 N (with N = κ₁²/κ₂), and in particular the classical lower bound γ_2 ≥ (4)/(3)γ_1^2. We classify all equality cases, treat the unretained case M = 0 separately, show that the sharpened bound is attained at positive ε (e.g. ε = 1/4, τ = Λ = θ = 1) while the ratio γ₂/γ₁² approaches 4/3 as an infimum without attaining it for ε > 0, and note that the value γ₂/γ₁² = 5/3 also occurs with retention. Consistency checks of Sánchez’s published recurrences, adjoint sensitivity relations, parameter derivatives, and tail-reversal sum rules are collected in the appendix.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| glkm-cumulant-bound-reproduction-1.0.1.zip |  | `37b41186bc5f3790128f44bd2348c44bd9255b4fd3505ce5f78465434053d363` | [Zenodo](https://zenodo.org/records/25622637/files/glkm-cumulant-bound-reproduction-1.0.1.zip?download=1) |
| Jung_2026_glkm-cumulant-bound.pdf |  | `8f91d4e1684da147ad64fb34af743d6de46555aa19bbec7aa9d8e04f5c7463c5` | [Zenodo](https://zenodo.org/records/25622637/files/Jung_2026_glkm-cumulant-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`GlkmBound.lean`, `GlkmBound.out`, `GlkmIdentities.lean`, `GlkmIdentities.out`, `README.md`, `SHA256SUMS`, `check_independent_glkm.out`, `check_independent_glkm.py`, `glkm-cumulant-bound-1.0.1.tex`, `verify_glkm_identities.out`, `verify_glkm_identities.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `GlkmBound.lean`: `'GlkmBound.five_thirds_with_retention' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `GlkmIdentities.lean`: `'GlkmIdentities.thm4_tail_reversal_sum_rule' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_glkm.py` (-ISB, -ISBO): `RESULT: ALL PASS`
- `verify_glkm_identities.py` (-ISB, -ISBO): `BODY_SHA256: 1e9facc0d447e25d5e527196d2891945effbbda6259f2fedcace9dc45318b891`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25622637](https://doi.org/10.5281/zenodo.25622637) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615483](https://doi.org/10.5281/zenodo.25615483) |

## Cite

```bibtex
@misc{jung25615482,
  author = {Jung, Henry Chan},
  title = {A Sharp Lower Bound on Excess Kurtosis for Impulse Injections, with a Diluted Bound for Gaussian Injections, in the Generalized Lumped Kinetic Model of Linear Chromatography},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622637}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
