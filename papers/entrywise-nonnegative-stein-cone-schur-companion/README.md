# The Entrywise-Nonnegative Stein Cone for Schur Companion Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25578996](https://doi.org/10.5281/zenodo.25578996) · [All versions: 10.5281/zenodo.25578995](https://doi.org/10.5281/zenodo.25578995) · [Zenodo record](https://zenodo.org/records/25578996)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, entrywise-nonnegative stein cone, schur companion matrices, the entrywise-nonnegative stein cone for schur companion matrices

## Abstract

Wang, Colaneri, and Chen recently proved that the unique solution of the continuous-time Lyapunov equation XA + A^(⊤)X = −Q for a real Hurwitz controller companion matrix A and any symmetric Q ≽ 0 is entrywise nonnegative, whereas the direct discrete-time Stein analogue X − A^(⊤)XA = Q fails in general for Schur companion matrices. They posed the open direction of characterizing the Schur companion matrices and positive-semidefinite forcing matrices for which the Stein solution is entrywise nonnegative in the original coordinates. We study the universal cone K_(n) of n × n Schur companion matrices whose Stein solution is entrywise nonnegative for every symmetric Q ≽ 0. For arbitrary n ≥ 2, we prove a dual semidefinite characterization via the adjoint Stein matrices P^((k, ℓ)), a universal operator-norm barrier |A|_2 ≥ 1/√(2) (and ∥A∥_(F)² ≥ 1/2), and a deadbeat obstruction proving a₀ ≠ 0 is necessary. For n = 2, we give an airtight four-quadrant proof of the exact semialgebraic classification K₂ = {(a₀, a₁) ∈ 𝒮₂: a₀ > 0, a₁ > 0, a₀ + a₁ ≥ 1}, which occupies exact area 1 (one quarter of the open Jury triangle 𝒮₂, compared to one half for Q = I₂), and exhibit a strict non-containment witness showing that A ∈ K₂ does not preserve entrywise nonnegativity under non-PSD entrywise-nonnegative symmetric forcing. For n = 3, we prove that K₃ has nonempty strict interior via the exact witness (1/2, 6/5, 1) and present exact rational verification over all 553 step-1/5 lattice points in 𝒮₃ supporting the conjectural hyperplane characterization K₃ = 𝒮₃ ∩ {a₀ > 0, a₂ > 0, a₁ ≥ 1} with boundary nullvector (1, 0, −1)^(⊤).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_entrywise-nonnegative-stein-cone-schur-companion.pdf |  | `6f90f3d98c149200c4aca57e07714863d4db453ea75fd0b0b40c5b18702bc5e8` | [Zenodo](https://zenodo.org/records/25578996/files/Jung_2026_entrywise-nonnegative-stein-cone-schur-companion.pdf?download=1) |
| entrywise-nonnegative-stein-cone-schur-companion-reproduction-1.0.0.zip |  | `158f10c273df76845c5d3f2a7c6caa0f9eac133495dd304b5e75ca409be26906` | [Zenodo](https://zenodo.org/records/25578996/files/entrywise-nonnegative-stein-cone-schur-companion-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_schur_stein_cone.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578996](https://doi.org/10.5281/zenodo.25578996) |

## Cite

```bibtex
@misc{jung25578995,
  author = {Jung, Henry Chan},
  title = {The Entrywise-Nonnegative Stein Cone for Schur Companion Matrices},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25578996}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
