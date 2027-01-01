# Single-Period Non-Solvability and Non-Normal Stein Gaps for Sampled-Data Lyapunov Inequalities

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25579102](https://doi.org/10.5281/zenodo.25579102) · [All versions: 10.5281/zenodo.25579101](https://doi.org/10.5281/zenodo.25579101) · [Zenodo record](https://zenodo.org/records/25579102)

**Keywords:** sampled-data systems, Lyapunov inequality, Stein inequality, system aliasing, stability degree, spectral abscissa, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Liu, Banno, Funada, and Azuma (arXiv:2612.25567v1) studied data-driven characterization of the shifted continuous-time Lyapunov inequality (A + Δ)^(⊤)P + P(A + Δ) ≺ 0 (eq. (4)) from uniformly sampled trajectories, derived a necessary condition ℱ_(𝒟)(P) (eq. (16)) assuming rank (X₀) = n, observed numerically that (16) is not always equivalent to (4), and asked in Section V whether equivalence (Problem 1) is solvable at all. We give a sharp negative answer for every fixed single sampling period T > 0 and every state dimension n ≥ 2: via classical system aliasing (Yue, Thunberg, and Gonçalves, arXiv:1605.06973v1), there exist Hurwitz matrices A₁, A₂ ∈ ℝ^(n × n) generating identical sampled datasets for all k ≥ 0 such that a single matrix P = diag (1, 2, I_(n − 2)) ≻ 0 satisfies (4) for A₁ and violates (4) for A₂ (with leading 2 × 2 minor 8 − ω² ≤ −28 < 0 whenever 0 < T ≤ π/3). In contrast, for n = 1 equivalence holds trivially for all T > 0. Second, even without aliasing, non-normal shear dynamics A=(smallmatrix-1 & c 0 & -1smallmatrix) separate the discrete Stein inequality I₂ − M(T)^(⊤)M(T) ≻ 0 from continuous Lyapunov stability for fixed P = I₂, with exact rational witnesses c = 2 and c = 11/5 at T = 1. Third, we recall that the classical Stein/Lyapunov theorem accounts for why the existential feasibility threshold α(A) < −μ in their numerical tests is independent of T, and we certify the Section III-B benchmark matrix in exact rational arithmetic: α(A) ∈ (−1.417781, −1.417780) (confirming their −1.4178 bound) and exact Sylvester leading principal minors for P₁ = I₃ and P₂ = diag (2, 1, 1). Whether dense multirate sampling restores equivalence in general remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sampled-data-lyapunov-aliasing-reproduction-1.0.0.zip |  | `e212bf08e5c47dc7194bf77afcad66c203d72f2341c157312432ba041dffa978` | [Zenodo](https://zenodo.org/records/25579102/files/sampled-data-lyapunov-aliasing-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sampled-data-lyapunov-aliasing.pdf |  | `5c370534d0cdb6b26759da6850ee4d2b04672f2278132e85db008cdcb294a67a` | [Zenodo](https://zenodo.org/records/25579102/files/Jung_2026_sampled-data-lyapunov-aliasing.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LyapunovAliasingProof.lean`: `'LyapunovAliasingProof.thm6_benchmark_sec3b_p1_p2_sylvester_pd' does not depend on any axioms`
- `check20.py` (-ISB, -ISBO): `(c) -(A'^T P + P A') = [[Fraction(2, 1), Fraction(-471, 25)], [Fraction(-471, 25), Fraction(8, 1)]]  det = -211841/625 (`
- `verify_lyapunov_aliasing.py` (-ISB, -ISBO): `SUMMARY 20/20 ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579102](https://doi.org/10.5281/zenodo.25579102) |

## Cite

```bibtex
@misc{jung25579101,
  author = {Jung, Henry Chan},
  title = {Single-Period Non-Solvability and Non-Normal Stein Gaps for Sampled-Data Lyapunov Inequalities},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25579102}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
