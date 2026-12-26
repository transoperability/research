# Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25578829](https://doi.org/10.5281/zenodo.25578829) · [All versions: 10.5281/zenodo.25578828](https://doi.org/10.5281/zenodo.25578828) · [Zenodo record](https://zenodo.org/records/25578829)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, polynomial equilibrium bounds, power-utility consistency, resource-dependent weight-scaled congestion games

## Abstract

Siialov, Suzdaltsev, and Zhukov recently introduced congestion games with resource-dependent weights and weight-scaled payoffs (RDWS games), proving an asymptotic (1 + o(1))-approximate pure Nash equilibrium (PNE) theorem and leaving open (i) refining the finite-n approximation rate for specific classes such as polynomial cost functions, and (ii) characterizing consistent sets of utility and cost functions for singleton RDWS games. On the first problem, we establish explicit finite-n approximation bounds at minimizers of regularized integral potentials for nonnegative-coefficient polynomial RDWS cost games (with arbitrary singleton or non-singleton strategy sets and unbounded weights): (d + 1)-approximate PNEs in general (improving to 1 + O(d/n) for bounded weights), (4)/(3)-approximate PNEs for quadratic costs via the diagonal regularizer _2^* = (2)/(3) (which we prove is minimax within the one-parameter diagonal family), and (25)/(14)-approximate PNEs for cubic costs via _3 = (3)/(4). We also construct a bounded-weight family whose unique unregularized Φ_(c) minimizer has deviation ratio 1 + Ω(d/n) (reaching 36/25 > 4/3 at d = 2, n = 7, whereas Φ^((2/3)) selects an exact PNE), while noting that the precise convergence rate of the best approximate equilibrium remains open. On the second problem, we prove that every 2-player singleton RDWS game with arbitrary nondecreasing costs (or nonincreasing utilities) admits a PNE, complementing the 2-resource theorem of Siialov et al., and establish explicit power-utility counterexamples: homogeneous f(x) = x^(−8/9) fails PNE existence across all 4,096 full-availability profiles (whereas f(x) = x⁻¹ on the same weight matrix admits a PNE), f(x) = x⁻² fails PNE existence under restricted strategies, and f(x) = x^(−1/2) admits a 6-step strict improvement cycle.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.0.zip | 136,131 | `97efe050b69a17952a0bb5edf05a82906f90764cbff40dad0112dd9b9e476bfa` | [Zenodo](https://zenodo.org/records/25578829/files/polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf](Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf) | 123,266 | `7682d397d31c66d5dbb607c4929f05f169d9d5047c39593c058400fc881a621d` | [Zenodo](https://zenodo.org/records/25578829/files/Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rdws_bounds.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578829](https://doi.org/10.5281/zenodo.25578829) |

## Cite

```bibtex
@misc{jung25578828,
  author = {Jung, Henry Chan},
  title = {Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25578829}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
