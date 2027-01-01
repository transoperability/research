# Rational Bounds for Symmetric Spectra of 7 × 7 Locally Positive Semidefinite Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25651099](https://doi.org/10.5281/zenodo.25651099) · [All versions: 10.5281/zenodo.25578798](https://doi.org/10.5281/zenodo.25578798) · [Zenodo record](https://zenodo.org/records/25651099)

**Keywords:** locally positive semidefinite matrices, symmetric spectra, Parseval frames, Delsarte linear programming bound, Gerzon bound, rational certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For positive integers n ≥ d ≥ 2 and 1 ≤ k ≤ n − d, let t_(n, d, k) denote the least real number t such that (1, …, 1, t, …, t) (with t repeated k times) is the spectrum of an n × n real symmetric matrix whose every d × d principal submatrix is positive semidefinite. Acevedo, Blekherman, Debus, Lee, and Riener determined t_(n, d, k) for n ≤ 6 (their Table 1) and proved the duality t_(n, d, k) = t_(n, k, d) when d + k = n (their Lemma 3.12), leaving n = 7 with d + k ≤ 5 open. We establish exact rational upper bounds and algebraic or linear programming lower bounds for the three open 7 × 7 triples (n, d, k) ∈ {(7, 2, 2), (7, 3, 2), (7, 2, 3)}: √(15) - 5 ≤ t_7,2,2 ≤ -(117)/(133), √(2) - 2 ≤ t_7,3,2 ≤ -(13)/(37), √(2) - 2 < t_7,2,3 ≤ -(1)/(2). The upper bounds for (7, 2, 2) and (7, 3, 2) are certified by explicit rational Parseval frames in ℚ^(2 × 7) that strictly improve upon the regular 7-gon; for (7, 2, 2), our certificate α = 133/250 = 0.532 lies 11/4250 above the numerically conjectured asymptotic value 9/17 of Acevedo et al., for which no explicit n = 7 construction is known. For (7, 2, 3), we prove strictness of the global lower bound via Gerzon’s bound on equiangular lines in ℝ³, construct a 7-vector cube-axes-and-diagonals frame achieving t = −1/2 with 18 of 21 principal 2 × 2 minors tight, and prove via a rational degree-4 Delsarte polynomial that every equal-norm frame satisfies α_(eq)(7, 2, 3) > 33/50 (t_(eq)(7, 2, 3) > −17/33), within 1/150 in α = 1/(1 − t) of the upper bound 2/3. The four explicit rational certificates and polynomial inequalities are checked in exact rational arithmetic by a self-contained standard-library script, while the global lower-bound arguments are proved analytically in the text.

Open question. The exact values of t_(7, 2, 2), t_(7, 3, 2), and t_(7, 2, 3) remain undetermined. In particular, it is open whether t_(7, 2, 3) = −1/2 holds unconditionally over all (not necessarily equal-norm) rank-3 projections P ∈ ℝ^(7 × 7), and whether the (7, 2, 2) optimum reaches the numerically conjectured value α = 9/17 of [cited in the paper] (and if so, whether a rational certificate exists). Start here. The smallest and sharpest open problem is unconditional optimality of t_(7, 2, 3) = −1/2 (α_(7, 2, 3) = 2/3), where the equal-norm gap is only 1/150 in α. The release archive provides for checking higher-degree Delsarte polynomials or …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rational-bounds-symmetric-spectra-7-7-reproduction-1.0.1.zip | 141,159 | `1e8718d56be06623d64dde40c6ffccc2b39fb96ef9cd9808273056f836b51751` | [Zenodo](https://zenodo.org/records/25651099/files/rational-bounds-symmetric-spectra-7-7-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf](Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf) | 122,115 | `4b2e748921e60a145d113d9513a7848b6ab93d3d7c05b185ef83a0b783e5a5f6` | [Zenodo](https://zenodo.org/records/25651099/files/Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_n7_lpsd_bounds.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651099](https://doi.org/10.5281/zenodo.25651099) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578799](https://doi.org/10.5281/zenodo.25578799) |

## Cite

```bibtex
@misc{jung25578798,
  author = {Jung, Henry Chan},
  title = {Rational Bounds for Symmetric Spectra of 7 × 7 Locally Positive Semidefinite Matrices},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25651099}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
