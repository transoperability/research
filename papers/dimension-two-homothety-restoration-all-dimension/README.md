# Dimension-two homothety restoration and all-dimension four-step symmetry breaking on off-center hypercubes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25312449](https://doi.org/10.5281/zenodo.25312449) · [All versions: 10.5281/zenodo.25312448](https://doi.org/10.5281/zenodo.25312448) · [Zenodo record](https://zenodo.org/records/25312449)

**Keywords:** pedal polytope, hypercube, off-center pedal point, four-step symmetry breaking, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work on off-center pedal polytopes showed that shifting the pedal point along a coordinate axis P = (t, 0, 0) (0 < |t| < 1) in the three-dimensional unit cube C₃ = [−1, 1]³ breaks both the two-step and four-step homothetic returns into a non-cubic square frustum. Relaxing the d = 3 dimension assumption to arbitrary dimension d ≥ 2 on the unit hypercube C_(d) = [−1, 1]^(d) with P = (t, 0, …, 0) (t ∈ (−1, 1)) reveals a sharp dimensional dichotomy. At the origin P = 0, D_0^2(C_d)=(1)/(d)C_d and D_0^4(C_d)=(1)/(d^2)C_d for every d ≥ 2. For t ≠ 0, the two-step iterate 𝒟_(P)²(C_(d)) breaks symmetry in every dimension d ≥ 2 via the dimension-canceling half-width difference w₋(t) − w₊(t) = 4t/((1 + (d − 1)(1 − t)²)(1 + (d − 1)(1 + t)²)). At step 4, however, dimension d = 2 is an exact exception: 𝒟_(P)⁴(C₂) restores exact square homothety (up to translation) with half-width (1 − t²)/((t² − 2t + 2)(t² + 2t + 2)) for all t ∈ (−1, 1), whereas for every d ≥ 3 the opposite (d − 1)-cube facet half-widths satisfy an explicit factored rational identity containing the factor (d − 2) and vanishing on (−1, 1) if and only if t = 0. Exact rational replay confirms all identities across d ∈ {2, …, 10} and nine rational t-samples (81 cases). Keywords: pedal polytope, hypercube, off-center pedal point, four-step symmetry breaking.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_dimension-two-homothety-restoration-all-dimension.pdf](Jung_2026_dimension-two-homothety-restoration-all-dimension.pdf) | 87,511 | `a9bb549f9c19237c60298c7151a00107b17c074cf928d75169153ed8311dcf02` | [Zenodo](https://zenodo.org/records/25312449/files/Jung_2026_dimension-two-homothety-restoration-all-dimension.pdf?download=1) |
| dimension-two-homothety-restoration-all-dimension-reproduction-1.0.0.zip | 92,108 | `c9b414beb5daca05dd06d780ba2d2e762a7f2009de9d2eeed409689a0acc6460` | [Zenodo](https://zenodo.org/records/25312449/files/dimension-two-homothety-restoration-all-dimension-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `HYPERCUBE_PEDAL_PASS cases=81 d2_square=9/9 d3plus_break=64/64 nc1=True nc2=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25312449](https://doi.org/10.5281/zenodo.25312449) |

## Cite

```bibtex
@misc{jung25312448,
  author = {Jung, Henry Chan},
  title = {Dimension-two homothety restoration and all-dimension four-step symmetry breaking on off-center hypercubes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25312449}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
