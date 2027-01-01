# Exact Continued-Fraction Denominator-Optimal Rational Brackets for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25487376](https://doi.org/10.5281/zenodo.25487376) · [All versions: 10.5281/zenodo.25416502](https://doi.org/10.5281/zenodo.25416502) · [Zenodo record](https://zenodo.org/records/25487376)

**Keywords:** Mean-MAD-variance, third central moment, continued fractions, Stern-Brocot tree, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Previous exact certification for the square-root scale s = √(D(R,d,v)) in bounded-support mean–MAD–variance third-moment envelopes established necessary-and-sufficient radical-free predicates over nested decimal grids (10^(k)). Here we drop the restriction to powers of 10 and optimize directly over all rational denominators. First, we prove an exact radical-free admissibility and upper-endpoint comparison test for any rational r ∈ ℚ_(> 0) on the branch-guarded admissible interval (A, U), where U = min (s_(e), S_(L)). Second, via an accelerated Stern–Brocot mediant search, we compute the unique simplest rational witness r^(*) = p^(*)/q^(*) ∈ (A, U) of globally minimal denominator q^(*) without evaluating any square root. Third, using exact integer quadratic-surd continued-fraction recurrences for s = √(D), we extract the first convergent enclosing bracket [ℓ_(m), u_(m)] ⊂ (A, U) satisfying ℓ_(m) ≤ s ≤ u_(m). Across 238 verified strict-interior rational cases, q^(*) < 10^(k_(grid)^(*)) holds in 238/238 cases (up to 333.3× reduction, with r^(*) = 1/3 vs. 10³), and continued-fraction brackets satisfy max (q_(ℓ), q_(u)) < 10^(k_(grid)^(*)) in 215/238 cases (90.3%).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-continued-fraction-denominator-optimal-rational.pdf |  | `ebcc39d1db7e6762e42b5788fd48408b42792ecd6b863c611b5ddbb5196bcd38` | [Zenodo](https://zenodo.org/records/25487376/files/Jung_2026_exact-continued-fraction-denominator-optimal-rational.pdf?download=1) |
| exact-continued-fraction-denominator-optimal-rational-reproduction-1.0.1.zip |  | `a10228437dec7a0b50b33e29cd62f9490b30a09afd6dfee9d513c86c53f22085` | [Zenodo](https://zenodo.org/records/25487376/files/exact-continued-fraction-denominator-optimal-rational-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_cf_brackets.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_cf_brackets.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25487376](https://doi.org/10.5281/zenodo.25487376) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25416503](https://doi.org/10.5281/zenodo.25416503) |

## Cite

```bibtex
@misc{jung25416502,
  author = {Jung, Henry Chan},
  title = {Exact Continued-Fraction Denominator-Optimal Rational Brackets for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25487376}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
