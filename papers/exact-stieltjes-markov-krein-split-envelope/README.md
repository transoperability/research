# Exact Stieltjes-Markov-Krein Split Envelope, Quadratic Critical Point, and Complete Solution of the Bounded Third Central Moment Problem

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25443015](https://doi.org/10.5281/zenodo.25443015) · [All versions: 10.5281/zenodo.25428725](https://doi.org/10.5281/zenodo.25428725) · [Zenodo record](https://zenodo.org/records/25443015)

**Keywords:** bounded moments, mean absolute deviation, Stieltjes envelope, third central moment, skewness, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a centered random variable Y ∈ [−L, R] with L, R > 0, L + R = 1, fixed mean absolute deviation d = 𝔼|Y|, and fixed variance v = 𝔼[Y²], the affine Cauchy–Schwarz split bound U_(cs)(L, d, v) of [17] replaces 𝔼[Y₊³] by the linear cap R 𝔼[Y₊²]. We replace that cap with the exact two-moment Stieltjes–Markov–Kreı̆n upper bound on [0, R], obtaining f_R(y) = R (v - (dy)/(2)) - ((Rd)/(2) - v + (dy)/(2))^2R(1 - (d)/(2y)) - (d)/(2) - (dy^2)/(2),parameterized by y = 2𝔼[Y₋²]/d. We prove that f_(R) achieves the exact global supremum U_(st)(L, d, v) = sup 𝔼[Y³] over all probability measures on [−L, R] matching (0, d, v) for v < v_(2pt, R) (complementing the v ≥ v_(2pt, R) boundary branch), attained by the three-point law −y, x^(*)(y), R (and symmetrically L_(st)(L, d, v) = −U_(st)(R, d, v)). Moreover, its derivative factors cleanly asf_R'(w) = -(2(x^*(y)+y))/(y((2R-d)y - Rd)) Q(y), Q(y) = (2R-d)y^2 + R(R-2d)y + R(v-Rd),so every interior extremum is governed by the larger root y₂ of a convex quadratic. Across all 1,230 feasible grid points of [17] (2,460 one-sided problems), exact rational certification using Fraction and math.isqrt verifies W_(st) ≤ W_(cs) on 1,230/1,230 points (1,206 strict wins, 98.0%; 24 ties), exact two-point boundary sharpness on 30/30 left and 30/30 right slices, and 100.0% collapse (W_(st) = 0) at both (1/2, 1/3, 1/9) (vs. W_(cs) = 7/144) and (1/5, 4/15, 2/25) (vs. W_(cs) = 86/3125). Comparing against twice the two-point radical magnitude2B_{rad} = 4v^{3/2}{v-d^2}/d yields 637 strict wins (51.8%), 264 exact lower-wall equalities (21.5%), and 329 interior points (26.7%) where a feasible three-point law strictly exceeds B_(rad). Finally, we give a self-contained proof of the sharp global width cap width ≤ v(1 − v/(LR)) ≤ 1/16 (and D³/16 for interval length D) with exact deficit identity and unique peak witness (L, d, v) = (1/2, 1/3, 1/8), bypassing the invalid hybrid interpretation in [16].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-stieltjes-markov-krein-split-envelope-reproduction-1.0.1.zip |  | `157bd6252bfd272abdfbd4c6a6143ee276c00523a6d0d4d67d4c8c82ddbcaa40` | [Zenodo](https://zenodo.org/records/25443015/files/exact-stieltjes-markov-krein-split-envelope-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-stieltjes-markov-krein-split-envelope.pdf |  | `902ef1af801513f639c21599cd971e8bfe8dda62a5a8c4295e0dac18d51e1f94` | [Zenodo](https://zenodo.org/records/25443015/files/Jung_2026_exact-stieltjes-markov-krein-split-envelope.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_stieltjes_split.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_stieltjes_split.py` (-ISB, -ISBO): `PASSED=22 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25443015](https://doi.org/10.5281/zenodo.25443015) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25428726](https://doi.org/10.5281/zenodo.25428726) |

## Cite

```bibtex
@misc{jung25428725,
  author = {Jung, Henry Chan},
  title = {Exact Stieltjes-Markov-Krein Split Envelope, Quadratic Critical Point, and Complete Solution of the Bounded Third Central Moment Problem},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25443015}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
