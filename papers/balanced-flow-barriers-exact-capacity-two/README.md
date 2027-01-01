# Balanced-flow barriers and exact capacity-two two-sided OCRS bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25856220](https://doi.org/10.5281/zenodo.25856220) · [All versions: 10.5281/zenodo.25838689](https://doi.org/10.5281/zenodo.25838689) · [Zenodo record](https://zenodo.org/records/25856220)

**Keywords:** online contention resolution, two-sided OCRS, asymmetric trading prophets, balanced flow, target distribution barrier, discrete Laplace, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Aggarwal, Gupta, Wang, and Zhao (arXiv:2612.47460v1, following arXiv:2607.01516v1) formulate two-sided Online Contention Resolution Schemes (OCRS) on {0, …, B}, obtaining 1/3-selectability at B = 1 and 1-O(√(log B/B)) at large B. We study schemes that follow target laws under the signed-action arrival constraint q⁻ + q⁺ ≤ 1. Splitting each arrival into a balanced exchange and a one-sided net step lets the discrete Laplace decay equal the compression factor, with loss (1+o(1))√(log B/B). Every target scheme has ε²B + ε ≥ 1, and every shift-invariant one satisfies ε>c√(log B/B) for every fixed c<1/√(2) and all sufficiently large B (sharpening the constant from 1/√(8)). At B = 2 the optimal target scheme has selectability exactly (2e)/(1+4e)≈0.45789, attained for every arrival with q⁻ + q⁺ ≤ 1; within piecewise-linear symmetric families the optimum is 3/7.

Open question. Analytic targets for large B. Find non-shift-invariant targets with loss o(√(log B/B)), down to the barrier order 1/ B.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| balanced-flow-barriers-exact-capacity-two-reproduction-1.0.2.zip | 157,876 | `18f90707f31227c37c238ee5d04267adbf321c06835bb7cbf0cd8bf0373653d5` | [Zenodo](https://zenodo.org/records/25856220/files/balanced-flow-barriers-exact-capacity-two-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_balanced-flow-barriers-exact-capacity-two.pdf](Jung_2026_balanced-flow-barriers-exact-capacity-two.pdf) | 146,828 | `d9fd974944999e9a481cd4e8ff2038e223dd0853b2283aaa0ec92e33fa2a9c97` | [Zenodo](https://zenodo.org/records/25856220/files/Jung_2026_balanced-flow-barriers-exact-capacity-two.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_two_sided_ocrs.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED TWO_SIDED_OCRS_V1_0_0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25856220](https://doi.org/10.5281/zenodo.25856220) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25851948](https://doi.org/10.5281/zenodo.25851948) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25838690](https://doi.org/10.5281/zenodo.25838690) |

## Cite

```bibtex
@misc{jung25838689,
  author = {Jung, Henry Chan},
  title = {Balanced-flow barriers and exact capacity-two two-sided OCRS bounds},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856220}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
