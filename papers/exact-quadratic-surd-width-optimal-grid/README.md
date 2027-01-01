# Exact Quadratic-Surd Width-Optimal and Grid-Optimal Precision Certification for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25484564](https://doi.org/10.5281/zenodo.25484564) · [All versions: 10.5281/zenodo.25415784](https://doi.org/10.5281/zenodo.25415784) · [Zenodo record](https://zenodo.org/records/25484564)

**Keywords:** Mean-MAD-variance, third central moment, quadratic surd, exact rational verification, branch guard, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Conservative rational upper bounds for the square-root scale s = √(D(R,d,v)) in bounded-support mean–MAD–variance third-moment envelopes—progressing from tangent–secant linearization to two-sided Newton–Secant bracketing and quartic Heron approximations—tighten precision certificates dramatically, yet remain strictly sufficient rather than necessary. We replace conservative bounds altogether by exact, radical-free, necessary-and-sufficient rational predicates for both symmetric width precision (min (s − A, s_(e) − s) > 10^(−k)) and aligned decimal-grid enclosure (A < ℓ_(k) ≤ s ≤ u_(k) < s_(e)). First, we isolate the exact left-support contact guard a < L ⇔ S_(L) > 0 and D < S_(L)², showing that omitting it falsely admits boundary-clipped inputs such as (1/5, 3/10, 1/8). Second, we derive the exact edge quadratic identity α² − β²D = −4R³(2R − d)²P(v) and exact closed-form edge radical s_(e). Third, using exact sign tests on quadratic surds x + y√(D), we characterize the true strict-width optimum k_(width)^(*) and prove universal dominance of the grid optimum k_(grid)^(*) ≤ k_(width)^(*), separated sharply at (R, L, d, v) = (1/2, 1/2, 1/54,217/386370) where k_(grid)^(*) = 3 < 4 = k_(width)^(*). All claims are verified by an AST-clean pure-rational script with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-quadratic-surd-width-optimal-grid-reproduction-1.0.1.zip |  | `c672f23789e34ed4b901c6f977fd71cfec4d72608a4999bd530032412e6b4c52` | [Zenodo](https://zenodo.org/records/25484564/files/exact-quadratic-surd-width-optimal-grid-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-quadratic-surd-width-optimal-grid.pdf |  | `d6a65c8c0a9412509165bd3054bda31cc1e116a1cd0e5114ec0e2ff5a4bd6a6e` | [Zenodo](https://zenodo.org/records/25484564/files/Jung_2026_exact-quadratic-surd-width-optimal-grid.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_exact_surd.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_exact_surd.py` (-ISB, -ISBO): `SUMMARY PASSED=12 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25484564](https://doi.org/10.5281/zenodo.25484564) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25415785](https://doi.org/10.5281/zenodo.25415785) |

## Cite

```bibtex
@misc{jung25415784,
  author = {Jung, Henry Chan},
  title = {Exact Quadratic-Surd Width-Optimal and Grid-Optimal Precision Certification for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25484564}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
