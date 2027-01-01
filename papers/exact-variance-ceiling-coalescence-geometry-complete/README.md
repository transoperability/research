# Exact Variance Ceiling, Coalescence Geometry, and Complete Fiber Phase Diagram of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25466435](https://doi.org/10.5281/zenodo.25466435) · [All versions: 10.5281/zenodo.25466434](https://doi.org/10.5281/zenodo.25466434) · [Zenodo record](https://zenodo.org/records/25466435)

**Keywords:** kurtosis minimization, truncated distributions, variance ceiling, coalescence geometry, fiber phase diagram, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We close the global (d, v)-fiber classification of the pinned-endpoint kurtosis minimizer for a random variable supported on [−M, M] with mean offset d ∈ (0, M) and second moment v = 𝔼[X²]. Defining the two-point merger variance ceiling v_(2pt)(d; M):= M²d/(2M − d), we prove that d² < v_(2pt)(d; M) < Md for every 0 < d < M and establish the exact shared evaluation identity Q_max(v/M;d,v,M)=Q_cross(v/M;d,v,M)=-((M^2+v)(2M-d))/(M^2)(v_2pt(d;M)-v). This single factorization partitions the entire admissible (d, v) rectangle into three exact regimes: (i) the sub-ceiling feasible interior d² < v < v_(2pt)(d; M), where v/M < a_(cross) < a_(max) holds globally and both branch tilts satisfy θ_(cross) > 0 and θ_(max) > 0; (ii) the coalescence curve v = v_(2pt)(d; M), where both roots collide exactly at a_(*) = v/M = Md/(2M − d) with common fourth-moment proxy γ_(2pt)(d; M) = 2M³d(M − d)/(2M − d)² satisfying γ_(2pt)²d² = 4v_(2pt)³(v_(2pt) − d²); and (iii) the super-ceiling infeasible region v > v_(2pt)(d; M), where a_(max) < v/M and θ_(max) < 0. We further derive exact linear endpoint thresholds separating the interior roots from the boundaries a = M/3 and a = M/2, yielding the critical ratio markers d/M = 1/2 and d/M = 2/3 along the coalescence locus. All identities are certified by exact rational arithmetic with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-variance-ceiling-coalescence-geometry-complete-reproduction-1.0.0.zip |  | `af6d36a0bab971b58e633d11dd43073b8cf2885a27d51bbb88fbd4ea1bd30c02` | [Zenodo](https://zenodo.org/records/25466435/files/exact-variance-ceiling-coalescence-geometry-complete-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-variance-ceiling-coalescence-geometry-complete.pdf |  | `6b070f427fe171f577c08c44ad3875245e1b6293e5e40cab68524e367b79d731` | [Zenodo](https://zenodo.org/records/25466435/files/Jung_2026_exact-variance-ceiling-coalescence-geometry-complete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_exact_fiber.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_exact_fiber.py` (-ISB, -ISBO): `SUMMARY=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466435](https://doi.org/10.5281/zenodo.25466435) |

## Cite

```bibtex
@misc{jung25466434,
  author = {Jung, Henry Chan},
  title = {Exact Variance Ceiling, Coalescence Geometry, and Complete Fiber Phase Diagram of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466435}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
