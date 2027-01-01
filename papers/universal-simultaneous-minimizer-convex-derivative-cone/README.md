# Universal Simultaneous Minimizer for the Convex-Derivative Cone Under Fixed Support, Mean Absolute Deviation, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25497728](https://doi.org/10.5281/zenodo.25497728) · [All versions: 10.5281/zenodo.25460646](https://doi.org/10.5281/zenodo.25460646) · [Zenodo record](https://zenodo.org/records/25497728)

**Keywords:** moment problem, mean absolute deviation, variance, convex-derivative cone, concave-derivative cone, sharp lower bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fix support bounds 0 < s ≤ M, mean absolute deviation d = 𝔼[|Y|], and variance v = 𝔼[Y²] for a centered real random variable Y ∈ [−s, M]. We characterize the exact feasible domain ℱ(s, M) of (d, v) and prove that the minimum of 𝔼[g(|Y|)] is attained simultaneously and uniquely across the entire convex-derivative cone 𝒢_(inc):= {g ∈ C¹([0, M]) ∩ C²((0, M]): g^(″) strictly increasing on (0, M), ∫₀^(M)u |g^(″)(u)| du < ∞} by a single explicit three-point distribution Y_(*), independent of g. By sign negation, Y_(*) is simultaneously the unique global maximizer for the concave-derivative cone 𝒢_(dec):= −𝒢_(inc), which contains |Y|^(p) for all 1 < p < 2. Whereas the corresponding universal maximizer of 𝒢_(inc) requires four parameter regimes, the universal minimizer collapses to only two regimes glued continuously along the ray v = sd: a symmetric interior three-point law {−v/d, 0, v/d} for v ≤ sd, and a short-side-pinned three-point law {−s, 0, 2v/d − s} for v > sd. The proof uses a single piecewise-quadratic dual minorant ψ(t) = g(0) + a₂t² + a₁t₊ + b₁t₋ together with an elementary weighted-average monotonicity argument requiring no discriminants. Combining Y_(*) with the previously established universal maximizer yields the exact, function-independent attainable interval [𝔼[g(|Y_(*)|)], 𝔼[g(|Y^(*)|)]] for every g ∈ 𝒢_(inc). All algebraic identities, feasibility boundaries, exact moment certificates for p ∈ {3, 4, 5, 6}, and a fractional witness at p = 3/2 are verified in exact rational arithmetic using pure fractions.Fraction (14/14 checks across 471 laws, 1,884 dual certificates, and 18,840 factorization evaluations).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_universal-simultaneous-minimizer-convex-derivative-cone.pdf](Jung_2026_universal-simultaneous-minimizer-convex-derivative-cone.pdf) | 151,613 | `0cf6232381095e6d43b63928cee82a2f0587239be39d67944a0650bb3e6e536c` | [Zenodo](https://zenodo.org/records/25497728/files/Jung_2026_universal-simultaneous-minimizer-convex-derivative-cone.pdf?download=1) |
| universal-simultaneous-minimizer-convex-derivative-cone-reproduction-1.0.1.zip | 194,120 | `a48d10cc5f59852e0ce449a5226be619a9c418349285ceebce495aa1ceabd85a` | [Zenodo](https://zenodo.org/records/25497728/files/universal-simultaneous-minimizer-convex-derivative-cone-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_cone_minimizer.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cone_minimizer.py` (-ISB, -ISBO): `LAWS=471,SYM=184,PIN=287,SEAM=41,CERTS=1884`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25497728](https://doi.org/10.5281/zenodo.25497728) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460647](https://doi.org/10.5281/zenodo.25460647) |

## Cite

```bibtex
@misc{jung25460646,
  author = {Jung, Henry Chan},
  title = {Universal Simultaneous Minimizer for the Convex-Derivative Cone Under Fixed Support, Mean Absolute Deviation, and Variance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25497728}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
