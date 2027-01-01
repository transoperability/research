# Two-Redshift Rigidity for Source-Position Transformations in Spherical Gravitational Lensing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25776148](https://doi.org/10.5281/zenodo.25776148) · [All versions: 10.5281/zenodo.25528016](https://doi.org/10.5281/zenodo.25528016) · [Zenodo record](https://zenodo.org/records/25776148)

**Keywords:** gravitational lensing, source-position transformation, mass-sheet degeneracy, multi-redshift lensing, Abel inversion, Eddington inversion, algebraic rigidity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In strong gravitational lensing, the source-position transformation (SPT) of Schneider and Sluse (2014) demonstrates that a single-plane lens mapping can be deformed while preserving observable image positions. A central question in time-delay cosmography is how much of this degeneracy survives once one demands globally analytic, strictly decreasing, finite-mass three-dimensional densities, a positive isotropic stellar phase-space distribution, exact agreement of the entire static resolved arc correspondence on a single source plane, and finite collections of exact stellar-kinematic and timing calibrations—and conversely, what minimal multi-redshift geometric datum breaks the degeneracy completely. Working over a spherical Plummer baseline κ₀(r) = K/(1 + r²)², we prove a sharp dichotomy. First, we prove via the far-field Abel potential kernel that both unconstrained compactly supported zero-mass outer perturbations and the rational SPT mode space generate interior gravitational potentials dense in C^(m)([0, 1]), and separately establish by finite-dimensional transversality that single-plane complete static arc correspondences together with any finite C¹ calibration and stellar observable maps whose joint derivative has full row rank on the rational SPT ansatz space admit locally continuous families of globally analytic, physically admissible rational-deflection lenses across a range of Hubble scales λ = H_(0, 2)/H_(0, 1). Second, we prove that adding a second source redshift destroys this freedom completely among single-deflector rational spherical models: over the Plummer baseline, even a single open interval of resolved image pairs at each of two distinct lensing efficiencies w₁ ≠ w₂ uniquely identifies the entire angular deflection α(s), and hence fixes H₀ from any nonzero time delay. Third, via an exact univariate reduction on the pair conic X² = −Y² − (k − 2)Y + k − 1, we upgrade the continuum rigidity theorem to a finite-pair certificate: d distinct image pairs (s ≠ t) with distinct pair products at each of two efficiencies force vanishing perturbation for odd degree-d rational models, illustrated by an explicit 11-pair second-plane Bernstein design with exact determinant 28422 ≢ 0 (mod 65537). All rational identities, 735 odd conic reductions, 10 general non-odd decompositions, 6 degree-bound sharpness checks, 5 non-mirror circle-rank checks, the 11-pair design determinant, the Eddington positivity margin, and four negative controls are machine-verified in pure rational arithmetic.

Open question. Non-rational analytic deflections and narrowing multi-redshift ring artefacts. Theorem (in the paper) uses the rational Laurent transport at infinity of D(s). Does an analogous two-redshift rigidity theorem hold for general meromorphic or real-analytic deflections α̃(s) decaying as O(1/s) on ℝ without assuming rationality, and how tightly do global analyticity, positivity, and radial monotonicity constrain or eliminate the multi-redshift ring artefacts of [cited in the paper]?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| resolved-arc-spt-reproduction-1.0.5.zip |  | `3047730d2343983e8e3ef734a592b33033d260b752e645cceeaa0df1cd2adc8f` | [Zenodo](https://zenodo.org/records/25776148/files/resolved-arc-spt-reproduction-1.0.5.zip?download=1) |
| Jung_2026_resolved-arc-spt.pdf |  | `ff12d86e9546e2d1063fb4cde822639f34cfccb6b1caf000cbe34db082cb9bf4` | [Zenodo](https://zenodo.org/records/25776148/files/Jung_2026_resolved-arc-spt.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_resolved_arc_spt.py` (-ISB, -ISBO): `RESOLVED_ARC_SPT_VERIFIED_OK reductions=735 nonodd=10 sharpness=6 circle_ranks=5 det11=28422 neg_controls=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25776148](https://doi.org/10.5281/zenodo.25776148) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25773288](https://doi.org/10.5281/zenodo.25773288) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25650034](https://doi.org/10.5281/zenodo.25650034) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25614292](https://doi.org/10.5281/zenodo.25614292) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25550993](https://doi.org/10.5281/zenodo.25550993) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25528017](https://doi.org/10.5281/zenodo.25528017) |

## Cite

```bibtex
@misc{jung25528016,
  author = {Jung, Henry Chan},
  title = {Two-Redshift Rigidity for Source-Position Transformations in Spherical Gravitational Lensing},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25776148}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
