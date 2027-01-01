# Exact Cost–Repeat Pareto Frontier for Weighted Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25645428](https://doi.org/10.5281/zenodo.25645428) · [All versions: 10.5281/zenodo.25623991](https://doi.org/10.5281/zenodo.25623991) · [Zenodo record](https://zenodo.org/records/25645428)

**Keywords:** lockstep fault detours, Pareto frontier, discrete convexity, greedy migration, axis repeats, quadratic fatigue, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Given a weighted fault-detour budget of μ plaquette hits partitioned into crosstalk axes, an unconstrained separable cost minimizer h⁽⁰⁾ typically concentrates hits on a single dominant axis a^(*), forcing consecutive axis repeats R_(axis)^(min)(h⁽⁰⁾) > 0. We determine the exact Pareto frontier C^(*)(R) = min {C(h): ∑_(p)h_(p) = μ, R_(axis)^(min)(h) ≤ R} over all integer repeat budgets R ≥ 0. Under any separable integer-convex cost C(h) = ∑_(p)f_(p)(h_(p)) (non-decreasing forward differences), the constrained optimum for budget R is achieved by migrating exactly t(R) = max {0, H_(a^(*))(h⁽⁰⁾) − U(R)} hits out of a^(*), where U(R) = ⌊(μ + R + 1)/2⌋, via a greedy two-block exchange between the largest backward marginal difference inside a^(*) and the smallest forward marginal difference outside a^(*). Each migrated hit reduces R_(axis)^(min) by exactly 2, producing a right-continuous parity staircase with non-decreasing marginal prices 0 ≤ δ₁ ≤ δ₂ ≤ … ≤ δ_(t₀) (strictly positive when h⁽⁰⁾ is unique, and permitting δ₁ = 0 free repeat elimination under boundary ties). Exhaustive verification across 545 integer compositions and 39 repeat-budget checks confirms exact agreement in every case.

Open question. Multi-level laminar Pareto frontier. When simultaneous repeat budgets (R₁, …, R_(L)) are imposed across an L-level laminar refinement tree, the feasible set forms a polymatroid intersection on axis totals. Does a polynomial-time greedy migration across nested ancestor boundaries still yield exactness, or do non-monotone trade-offs appear?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-joint-error-fatigue-crosstalk-pareto.pdf](Jung_2026_exact-joint-error-fatigue-crosstalk-pareto.pdf) | 131,699 | `c23f3ccc7f026970dca47c72441f97a5abad95b9fe1853d8346c36afc07e34a9` | [Zenodo](https://zenodo.org/records/25645428/files/Jung_2026_exact-joint-error-fatigue-crosstalk-pareto.pdf?download=1) |
| exact-joint-error-fatigue-crosstalk-pareto-reproduction-1.0.1.zip | 138,783 | `d2635ef90715f1690baaeeb2eb704ff49ece3edef5b824717b40043c933f3703` | [Zenodo](https://zenodo.org/records/25645428/files/exact-joint-error-fatigue-crosstalk-pareto-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq14.py` (-ISB, -ISBO): `SUMMARY PASSED=6 FAILED=0 COMPOSITIONS=545 R_CHECKS=39`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25645428](https://doi.org/10.5281/zenodo.25645428) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623992](https://doi.org/10.5281/zenodo.25623992) |

## Cite

```bibtex
@misc{jung25623991,
  author = {Jung, Henry Chan},
  title = {Exact Cost–Repeat Pareto Frontier for Weighted Lockstep Fault Detours},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25645428}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
