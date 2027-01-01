# Variance lock and smooth counterexample for behind-first games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25830080](https://doi.org/10.5281/zenodo.25830080) · [All versions: 10.5281/zenodo.25634622](https://doi.org/10.5281/zenodo.25634622) · [Zenodo record](https://zenodo.org/records/25830080)

**Keywords:** fair division, behind-first rule, variance Lyapunov function, Popoviciu inequality, rearrangement inequality, smooth counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate the end-of-game conjecture (Conjecture 18, Section III D, p. 12) of Lopez Diaz (arXiv:2612.33660v1) for the N-player behind-first fair-division rule: whether the final gain range D_(R) is uniformly bounded by C(v_(M − n) − v_(M − 1)) for all large M = nR. First, we prove an unconditional quadratic variance contraction and tail-lock invariant for all n ≥ 2 whose critical spread ratio ρ_(n) solves n⁴ρ² − 32ρ + 16 − n⁴ = 0, recovering Proposition 12(ii) (ρ₂ = 2) exactly at n = 2. Second, under a locked-window spread-ratio hypothesis on the actual round spreads (δ_(r − 1) ≤ ρ_(n)δ_(r) for r ∈ [r₁ + 1, R − 1] after catch-up has locked at some r₁ ≤ ⌊R/2⌋), we deduce the end-of-game law with explicit constant C(n) = √(2) n^5/28 for non-vanishing end slope, and with an explicit constant C(n, p) for polynomial flat ends satisfying f_(reg)^(′)(x) ∼ −cp(1 − x)^(p − 1) under the same lock-entry hypothesis prior to the final R₀ rounds (using an exact integral comparison for r_(n, p)(k)/r_(n, p)(k − 1)). Third, exact rational evaluations on (1 − x)^(p) over the tested ranges give ratios far above Lopez Diaz’s observed 4/3, yielding interval maxima 47/7,883/15, 25406/31, 93421/7, and 38588879/127 for n = 2 (p = 3, 4, 5, 6, 7) and 5,191/5, 14533/22, and 4672051/364 for n = 3 (p = 3, 4, 5, 6), together with single-point exact witnesses up to 525759276008217/59048 (p = 10, n = 3, R = 53); two rounds already show that a constant valid at every game length is unbounded as p → ∞, while the behaviour of the optimal constant for all large M is not decided here. Fourth, we disprove the conjecture as stated for every n ≥ 2 simultaneously using a single strictly decreasing C^(∞)([0, 1]) staircase flat to all orders at x = 1 (neither convex nor concave), and we show that the elementary example v_(k) = 1 + 10^(−k) exposes a one-sided wording defect in Eq. (19), for which we state the two-sided fix. The strictly convex C^(∞) flat-end case remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| behind-first-end-of-game-law-reproduction-1.0.5.zip |  | `b6fb315c1b214bfdad802897f871a2cc7d558e51a9c618911798e13fcd5aef2a` | [Zenodo](https://zenodo.org/records/25830080/files/behind-first-end-of-game-law-reproduction-1.0.5.zip?download=1) |
| Jung_2026_behind-first-end-of-game-law.pdf |  | `c92669c2d3bf37c3ced3464be1acd8b8e6dee3b79ae50dde34964bf9f79e6642` | [Zenodo](https://zenodo.org/records/25830080/files/Jung_2026_behind-first-end-of-game-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `independent_check_behind_first.py`, `paper`, `verify_behind_first_law.c`, `verify_behind_first_law.lean`, `verify_behind_first_law.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_behind_first_law.c` (-O0, -O3): `OUTPUT_DIGEST=d0188ab160e79b48`
- `verify_behind_first_law.lean`: `'LopezDiazBehindFirst.T10_cubic_quartic_universal_C_refutation' does not depend on any axioms`
- `independent_check_behind_first.py` (-ISB, -ISBO): `SUMMARY failures=0`
- `verify_behind_first_law.py` (-ISB, -ISBO): `OUTPUT_DIGEST=d0188ab160e79b48`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25830080](https://doi.org/10.5281/zenodo.25830080) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25780613](https://doi.org/10.5281/zenodo.25780613) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25751706](https://doi.org/10.5281/zenodo.25751706) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25641643](https://doi.org/10.5281/zenodo.25641643) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25637814](https://doi.org/10.5281/zenodo.25637814) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25634623](https://doi.org/10.5281/zenodo.25634623) |

## Cite

```bibtex
@misc{jung25634622,
  author = {Jung, Henry Chan},
  title = {Variance lock and smooth counterexample for behind-first games},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830080}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
