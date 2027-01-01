# Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25858001](https://doi.org/10.5281/zenodo.25858001) · [All versions: 10.5281/zenodo.25357858](https://doi.org/10.5281/zenodo.25357858) · [Zenodo record](https://zenodo.org/records/25858001)

**Keywords:** coordinate projection volumes, convex bodies, Minkowski quadratic inequality, Lorentzian polynomials, Shenfeld-van Handel equality theorem, B2AGI, Transoperability, Theory of Transoperability, ToT, Shenfeld--van Handel equality theorem

## Abstract

Weighted cubes: tables of projection volumes that convex bodies approach as closely as we like, yet never reach. June Huh asked (Volume polynomials, Conjecture 1.6) which nonnegative symmetric hollow matrices arise as codimension-two coordinate projection volumes of convex bodies, and Folkerts proved that in dimensions n ≥ 5 no strictly positive rank-three table lies even in the closure R_n. Here we cross into rank four and higher. For n ≥ 3, let ℛ_(n) denote the set of n × n hollow symmetric matrices recording the (n − 2)-dimensional volumes of all codimension-two coordinate projections of a nonempty compact convex set in ℝ^(n), and let R_n denote its closure. We prove that for every m ≥ 3 and any positive bit weights w₁, …, w_(m) > 0, the weighted Hamming matrix on the full m-cube {0, 1}^(m) (of dimension n = 2^(m) and rank m + 1, in particular rank 4 when m = 3) lies in R_n ∖ R_n, and that the same holds for the seven-label punctured cube {0, 1}³ {111} (of dimension n = 7 and rank 4). Both statements persist under arbitrary positive diagonal congruence and require no symmetry, polyhedral, or full-dimensionality assumption on the realizing compact convex set: lower-dimensional (flat) convex sets are excluded by a flat-body nonsingularity proposition following Folkerts’s hyperplane representation, while full-dimensional convex bodies are excluded via the Shenfeld–van Handel equality theorem. All off-diagonal entries of these matrices are strictly positive, and each matrix is attained in the limit by degenerating parallelotopes, but not exactly by any compact convex set. Among matrices with strictly positive off-diagonal entries that can be approximated but cannot be realized exactly, the least possible rank across dimensions n ≥ 5 is four; together with the six-label companion study, the dimension-specific minimum rank is four for n ∈ {6, 7, 8}, while the dimension-specific minimum remains open for n = 5 and for every n ≥ 9 (at n = 2^(m) Theorem 1 supplies rank-(m + 1) examples, hence an upper bound of m + 1, but not minimality). Six standalone standard-library Python scripts independently verify the finite combinatorial and exact integer-arithmetic steps of the proofs.

Open question. Does a strictly positive rank-four gap exist in dimension five? By Corollary (in the paper) and the principal-submatrix remark, every five-label principal submatrix D₅ of the punctured-cube limit D₇ lies in R_5 and has rank 4. Under the bit-permutation group S₃, the C(7, 2) = 21 deleted label pairs fall into six orbits distinguished by their Hamming-weight pair and pairwise Hamming distance: (0, 1) at distance 1 (3 pairs), (0, 2) at distance 2 (3 pairs), (1, 1) at distance 2 (3 pairs), (1, 2) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_weighted-cubes-punctured-cube-codimension-two.pdf](Jung_2026_weighted-cubes-punctured-cube-codimension-two.pdf) | 210,339 | `aa8c09e996073c527d9713112a0ce7a13b4ccb9b91ad3c09d0c9e56f8858b0d7` | [Zenodo](https://zenodo.org/records/25858001/files/Jung_2026_weighted-cubes-punctured-cube-codimension-two.pdf?download=1) |
| weighted-cubes-punctured-cube-codimension-two-reproduction-1.0.4.zip | 246,495 | `1043bec8acd631b4ccf968bd40d7bd3257ea6b56055f4bb75f403318c7636665` | [Zenodo](https://zenodo.org/records/25858001/files/weighted-cubes-punctured-cube-codimension-two-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_cube_combinatorics.py`, `verify_punctured_cube_one_square.py`, `verify_punctured_cube_short_elimination.py`, `verify_punctured_cube_signs.py`, `verify_punctured_cube_two_squares.py`, `verify_punctured_cube_zero_squares.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cube_combinatorics.py` (-ISB, -ISBO): `m 7 n 128 edges 448 squares 672 kernel 120 PASS`
- `verify_punctured_cube_one_square.py` (-ISB, -ISBO): `7 table checks; conditional product support passed`
- `verify_punctured_cube_short_elimination.py` (-ISB, -ISBO): `Same-slope elimination: 0 = 2. Unequal-slope control rejected (residual -1).`
- `verify_punctured_cube_signs.py` (-ISB, -ISBO): `omit f negative b requires -b-d`
- `verify_punctured_cube_two_squares.py` (-ISB, -ISBO): `5 finite support checks passed`
- `verify_punctured_cube_zero_squares.py` (-ISB, -ISBO): `23 supports, 16 partner pairs, 6000 determinant tests, 768 signed coefficient tests, 6 S3 orbits / 3 B3 orbits (21 pairs`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25858001](https://doi.org/10.5281/zenodo.25858001) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25851329](https://doi.org/10.5281/zenodo.25851329) |
| 1.0.2 | 2026-12-20 | [10.5281/zenodo.25438455](https://doi.org/10.5281/zenodo.25438455) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25357859](https://doi.org/10.5281/zenodo.25357859) |

## Cite

```bibtex
@misc{jung25357858,
  author = {Jung, Henry Chan},
  title = {Weighted Cubes and a Punctured Cube in Codimension-Two Coordinate Projection Volumes},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858001}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
