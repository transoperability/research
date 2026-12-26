# Rational Bounds for Symmetric Spectra of 7 × 7 Locally Positive Semidefinite Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25578799](https://doi.org/10.5281/zenodo.25578799) · [All versions: 10.5281/zenodo.25578798](https://doi.org/10.5281/zenodo.25578798) · [Zenodo record](https://zenodo.org/records/25578799)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, rational bounds, symmetric spectra, 7 × 7 locally positive semidefinite matrices

## Abstract

For positive integers n ≥ d ≥ 2 and 1 ≤ k ≤ n − d, let t_(n, d, k) denote the least real number t such that (1, …, 1, t, …, t) (with t repeated k times) is the spectrum of an n × n real symmetric matrix whose every d × d principal submatrix is positive semidefinite. Acevedo, Johnston, Meyer, and Plosker determined or bounded t_(n, d, k) for all cases with n ≤ 6 and for the boundary regime d + k = n, leaving n = 7 with d + k ≤ 5 open. We establish exact rational upper bounds and algebraic or linear programming lower bounds for the three open 7 × 7 triples (n, d, k) ∈ {(7, 2, 2), (7, 3, 2), (7, 2, 3)}: √(15) - 5 ≤ t_7,2,2 ≤ -(117)/(133), √(2) - 2 ≤ t_7,3,2 ≤ -(13)/(37), √(2) - 2 < t_7,2,3 ≤ -(1)/(2). The upper bounds for (7, 2, 2) and (7, 3, 2) are certified by explicit rational Parseval frames in ℚ^(2 × 7) that strictly improve upon the regular 7-gon. For (7, 2, 3), we prove strictness of the global lower bound via Gerzon’s bound on equiangular lines in ℝ³, construct a 7-vector cube-axes-and-diagonals frame achieving t = −1/2 with 18 of 21 principal 2 × 2 minors tight, and prove via a rational degree-4 Delsarte polynomial that every equal-norm frame satisfies t_(eq)(7, 2, 3) > −17/33, within 1/150 in the inverse-eigenvalue parameter α = 1/(1 − t) of the upper bound 2/3. All bounds are verified in exact rational arithmetic by a self-contained standard-library script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rational-bounds-symmetric-spectra-7-7-reproduction-1.0.0.zip | 128,520 | `7bb115388498ee851633409ab3617ffb39dd8c521fddf768c8a0a529f49fcdf1` | [Zenodo](https://zenodo.org/records/25578799/files/rational-bounds-symmetric-spectra-7-7-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf](Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf) | 113,930 | `efe8254f9d77ed8965c3a0bdce30c0e35863b40025272fec9ab4ad09ff7b1f95` | [Zenodo](https://zenodo.org/records/25578799/files/Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_n7_lpsd_bounds.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578799](https://doi.org/10.5281/zenodo.25578799) |

## Cite

```bibtex
@misc{jung25578798,
  author = {Jung, Henry Chan},
  title = {Rational Bounds for Symmetric Spectra of 7 × 7 Locally Positive Semidefinite Matrices},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25578799}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
