# Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25651351](https://doi.org/10.5281/zenodo.25651351) · [All versions: 10.5281/zenodo.25578828](https://doi.org/10.5281/zenodo.25578828) · [Zenodo record](https://zenodo.org/records/25651351)

**Keywords:** congestion games, resource-dependent weights, approximate pure Nash equilibrium, regularized potential, polynomial latency, power utility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Siialov, Suzdaltsev, and Zhukov recently introduced congestion games with resource-dependent weights and weight-scaled payoffs (RDWS games), proving an asymptotic (1 + o(1))-approximate pure Nash equilibrium (PNE) theorem and leaving open (i) refining the finite-n approximation rate for specific classes such as polynomial cost functions, and (ii) characterizing consistent sets of utility and cost functions for singleton RDWS games. On the first problem, we establish explicit finite-n approximation bounds at minimizers of regularized integral potentials for nonnegative-coefficient polynomial RDWS cost games (with arbitrary singleton or non-singleton strategy sets and unbounded weights): (d + 1)-approximate PNEs in general (improving to 1 + O(d/n) for singleton games with full strategy sets, monomial costs a_(r)x^(d), a fixed number of resources, and bounded weights and coefficients), (4)/(3)-approximate PNEs for quadratic costs via the diagonal regularizer _2^* = (2)/(3) (which we prove is minimax within the one-parameter diagonal family), and (25)/(14)-approximate PNEs for cubic costs via _3 = (3)/(4) (with sharp kernel constant (27)/(62 - 13√(13)) ≈ 1.78479). We also construct a bounded-weight family which, for each fixed d ≥ 2 and all L ≥ 15d (as well as d = 2, L = 2), has a unique unregularized Φ_(c) minimizer with deviation ratio 1 + Ω(d/n) (reaching 36/25 > 4/3 at d = 2, n = 7, whereas Φ^((2/3)) selects an exact PNE), while noting that the precise convergence rate of the best approximate equilibrium remains open. On the second problem, we note that every 2-player singleton RDWS game with arbitrary nondecreasing costs (or nonincreasing utilities) reduces to a 2-player unweighted singleton game with player-specific monotone payoffs and therefore admits a PNE by Milchtaich’s theorem (for which we also record a short self-contained proof), complementing the 2-resource theorem of Siialov et al.; we further establish explicit power-utility counterexamples: homogeneous f(x) = x^(−8/9) fails PNE existence across all 4,096 full-availability profiles (whereas f(x) = x⁻¹ on the same weight matrix admits a PNE), f(x) = x⁻² fails PNE existence under restricted strategies, and f(x) = x^(−1/2) admits a 6-step strict improvement cycle.

Open question. Three main questions remain open: (i) the precise finite-n convergence rate of the best approximate PNE in polynomial RDWS cost games (beyond the Φ_(c) minimizer); (ii) whether the power-utility family {x^(−q)} fails PNE existence for all q ∈ (0, 1) (or for all q ≠ 1), rather than only at the explicitly verified exponents q = 8/9 and q = 2; and (iii) whether quadratic or exponential cost functions ({x²}, {e^(ϕx)}) are consistent for singleton RDWS cost games. Start here. The smallest concrete open case is testing PNE existence for homogeneous f(x) = x^(−1/2) (where we already have a 6-step improvement cycle on n = 4, m = 3, leaving PNE nonexistence open) and testing whether any m = 3 singleton game fails …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.1.zip | 155,812 | `186e1f32fbcc83dcd72e3daf4b12293c70445073a0eb89ab3e20f46a12186e61` | [Zenodo](https://zenodo.org/records/25651351/files/polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf](Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf) | 138,370 | `8939f54f6900bdee0635b3340904091f302a564e4a41896654917a7483997792` | [Zenodo](https://zenodo.org/records/25651351/files/Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rdws_bounds.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651351](https://doi.org/10.5281/zenodo.25651351) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578829](https://doi.org/10.5281/zenodo.25578829) |

## Cite

```bibtex
@misc{jung25578828,
  author = {Jung, Henry Chan},
  title = {Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25651351}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
