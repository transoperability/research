# Polarised closure ranks on four baseline graphs and at two Gaussian ring models

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.18 · 2026-12-31 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25826026](https://doi.org/10.5281/zenodo.25826026) · [All versions: 10.5281/zenodo.24705124](https://doi.org/10.5281/zenodo.24705124) · [Zenodo record](https://zenodo.org/records/25826026) · [한국어](README_KO.md)

**Keywords:** polarimetric interferometry, closure invariants, baseline graphs, Gaussian rings, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the polarised Gaussian ring used by Kumar, Nityananda and Samuel in their study of source inference from closures, the closure Jacobian with respect to (R, σ, A₁, ϕ₁, m₀, k_(χ)) (total flux, centre and position-angle offset held fixed) on a specified six-antenna, twelve-baseline example motivated by theirs, with our own antenna positions, sampling and position-angle law, has numerical rank 4 at uniform electric-vector position angle and 6 at unit azimuthal twist. On the same twelve baselines, unrestricted, aligned-diagonal and unpolarised visibility assignments give numerical ranks 49, 26, 13 along their respective slices, and on every connected non-bipartite baseline graph with β₁ ≥ 1 the aligned-diagonal and unpolarised ceilings 4β₁ − 2 and 2β₁ − 1 are attained on open dense subsets of the two slices (Proposition and Remark). The calculation uses normalised Gram products of matrices accumulated along rooted walks. The archive program checks the numerical ranks by centred differences and a relative singular-value cutoff. Exact rational calculations give gain-action cokernel dimensions 49, 26, 18, 4 at four assignments, recovering the six-antenna non-bipartite count and the corresponding bipartite counts of Kumar, Nityananda and Samuel. This paper does not derive a joint closure likelihood and does not carry out the comparison of fundamental and non-fundamental cycle bases.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| astra-polarised-closure-incomplete-reproduction-1.0.18.zip |  | `b3f8ea90807b3d8442086b1802b0f679e213a03d500cc83f2122279d456b1167` | [Zenodo](https://zenodo.org/records/25826026/files/astra-polarised-closure-incomplete-reproduction-1.0.18.zip?download=1) |
| Jung_2026_astra-polarised-closure-incomplete.pdf |  | `0b5200b01d166d9dda669eb0470bc953a87bfc6c4cb5e5fc96887b8a3922c44b` | [Zenodo](https://zenodo.org/records/25826026/files/Jung_2026_astra-polarised-closure-incomplete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_astra_closure_v1.py` (-IB, -IBO): `ASTRA_POLARISED_CLOSURE_PASS gauge_n6e12=49 k33=26 c4=4 slices=49/26/13 ring_unif=4/6 ring_twist=6/6 trees=384 best_kapp`
- `verify_astra_closure_v2.py` (-IB, -IBO): `ASTRA_POLARISED_CLOSURE_V2_PASS c3_split=(22/2,22/2) ring_abs_err=3.58e-15 parity_err=1.12e-15 unif_null=2.62e-11 min_sv`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.18 | 2026-12-31 | [10.5281/zenodo.25826026](https://doi.org/10.5281/zenodo.25826026) |
| 1.0.17 | 2026-12-30 | [10.5281/zenodo.25775576](https://doi.org/10.5281/zenodo.25775576) |
| 1.0.16 | 2026-12-30 | [10.5281/zenodo.25760973](https://doi.org/10.5281/zenodo.25760973) |
| 1.0.15 | 2026-12-29 | [10.5281/zenodo.25747840](https://doi.org/10.5281/zenodo.25747840) |
| 1.0.14 | 2026-12-29 | [10.5281/zenodo.25739745](https://doi.org/10.5281/zenodo.25739745) |
| 1.0.13 | 2026-12-29 | [10.5281/zenodo.25735589](https://doi.org/10.5281/zenodo.25735589) |
| 1.0.12 | 2026-12-29 | [10.5281/zenodo.25734098](https://doi.org/10.5281/zenodo.25734098) |
| 1.0.11 | 2026-12-29 | [10.5281/zenodo.25727899](https://doi.org/10.5281/zenodo.25727899) |
| 1.0.10 | 2026-12-29 | [10.5281/zenodo.25725816](https://doi.org/10.5281/zenodo.25725816) |
| 1.0.9 | 2026-12-28 | [10.5281/zenodo.25719348](https://doi.org/10.5281/zenodo.25719348) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25691632](https://doi.org/10.5281/zenodo.25691632) |
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25675119](https://doi.org/10.5281/zenodo.25675119) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25668005](https://doi.org/10.5281/zenodo.25668005) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25622687](https://doi.org/10.5281/zenodo.25622687) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25534866](https://doi.org/10.5281/zenodo.25534866) |

## Cite

```bibtex
@misc{jung24705124,
  author = {Jung, Henry Chan},
  title = {Polarised closure ranks on four baseline graphs and at two Gaussian ring models},
  year = {2026},
  version = {1.0.18},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826026}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
