# Resonant Darboux bifurcations and zero-damping three-way families in the asymmetric nonsmooth Stommel two-box model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25638183](https://doi.org/10.5281/zenodo.25638183) · [All versions: 10.5281/zenodo.25638182](https://doi.org/10.5281/zenodo.25638182) · [Zenodo record](https://zenodo.org/records/25638183)

**Keywords:** Stommel two-box model, nonsmooth systems, structural identifiability, Darboux curves, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior invariant-curve analyses of the generalized nonsmooth Stommel two-box model excised both the 2: 1 damping resonance θ₃ = 2θ₄ and the asymmetric-switching resonance (3κ₊ + 2κ₋)θ₃ = (3κ₊ + 4κ₋)θ₄, where the three-way Darboux formulas become singular. Here we drop both non-degeneracy hypotheses and resolve all three resonant strata. First, at θ₃ = 2θ₄ ≠ 0, we prove that the hyperbolic branch V₂ collapses unconditionally via 0 ⋅ a = 3θ₄ ≠ 0, whereas the affine branches V₁(T) = aT + b (b = aθ₄/(κ₊(a − 1))) and V₃(T) = a₃T + b₃ (a₃ = 1 + ρ(1 − a), b₃ = −ρb, ρ = κ₊/κ₋) survive as a free-slope 1-parameter two-way reflected family for every a ∉ {1, 1 + ρ⁻¹}. Second, at (3κ₊ + 2κ₋)θ₃ = (3κ₊ + 4κ₋)θ₄ (θ₄ ≠ 0), V₁ and V₂ survive while a₃ = 0 forces the negative-branch curve V₃(T) ≡ b₃ ≠ 0 to collapse unconditionally. Third, at the double-degenerate zero-damping limit θ₃ = θ₄ = 0, b = b₃ = 0 and all three branches (V₁, V₂, V₃) survive simultaneously as a free-slope 1-parameter three-way Darboux family. A pure-rational Python verifier checks all degrees through 40 and rejects three negative controls with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| resonant-darboux-bifurcations-zero-damping-three-reproduction-1.0.0.zip | 72,245 | `6b6ec29c1096e4c915bc04262bc68f1f60e5b6026529d8d0711ccddb5c4b5f35` | [Zenodo](https://zenodo.org/records/25638183/files/resonant-darboux-bifurcations-zero-damping-three-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_resonant-darboux-bifurcations-zero-damping-three.pdf](Jung_2026_resonant-darboux-bifurcations-zero-damping-three.pdf) | 64,894 | `e09feafd7a493d246b3dd5ecac54cee8994e5b050ea5192c4bc44c1207cc6d66` | [Zenodo](https://zenodo.org/records/25638183/files/Jung_2026_resonant-darboux-bifurcations-zero-damping-three.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `pos_checks=8 pos_fails=0 neg_rejected=3/3 total_fails=0 case2_th3=19/14 case2_a3=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638183](https://doi.org/10.5281/zenodo.25638183) |

## Cite

```bibtex
@misc{jung25638182,
  author = {Jung, Henry Chan},
  title = {Resonant Darboux bifurcations and zero-damping three-way families in the asymmetric nonsmooth Stommel two-box model},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25638183}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
