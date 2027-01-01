# The Behind-First End-of-Game Law: A Variance Lock, Profile-Dependent Constants, and a Smooth Counterexample

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25641643](https://doi.org/10.5281/zenodo.25641643) · [All versions: 10.5281/zenodo.25634622](https://doi.org/10.5281/zenodo.25634622) · [Zenodo record](https://zenodo.org/records/25641643)

**Keywords:** fair division, behind-first rule, variance Lyapunov function, Popoviciu inequality, rearrangement inequality, smooth counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate the end-of-game conjecture (Conjecture 18, Section III D, p. 12) of Lopez Diaz (arXiv:2612.33660v1) for the N-player behind-first fair-division rule: whether the final gain range D_(R) is uniformly bounded by C(v_(M − n) − v_(M − 1)) for all large M = nR. First, we prove an unconditional quadratic variance contraction and tail-lock invariant for all n ≥ 2 whose critical spread ratio ρ_(n) solves n⁴ρ² − 32ρ + 16 − n⁴ = 0, recovering Proposition 12(ii) (ρ₂ = 2) exactly at n = 2. Second, under a locked-window spread-ratio hypothesis on the actual round spreads (δ_(r − 1) ≤ ρ_(n)δ_(r) for r ∈ [r₁ + 1, R − 1] after catch-up has locked at some r₁ ≤ ⌊R/2⌋), we deduce the end-of-game law with explicit constant C(n) = √(2) n^5/28 for non-vanishing end slope, and with an explicit constant C(n, p) for polynomial flat ends satisfying f_(reg)^(′)(x) ∼ −cp(1 − x)^(p − 1) under the same lock-entry hypothesis prior to the final R₀ rounds (using an exact integral comparison for r_(n, p)(k)/r_(n, p)(k − 1)). Third, exact rational evaluations on (1 − x)^(p) over the tested ranges refute any constant C < 38588879/127 (in particular Lopez Diaz’s observed C = 4/3), yielding 47/7,883/15, 25406/31, 93421/7, and 38588879/127 for n = 2 (p = 3, 4, 5, 6, 7) and 5,191/5, 14533/22, and 4672051/364 for n = 3 (p = 3, 4, 5, 6); whether the optimal constant is unbounded as p → ∞ remains open. Fourth, we disprove the conjecture as stated for every n ≥ 2 simultaneously using a single strictly decreasing C^(∞)([0, 1]) staircase flat to all orders at x = 1 (neither convex nor concave), and we show that the elementary example v_(k) = 1 + 10^(−k) exposes a one-sided wording defect in Eq. (19), for which we state the two-sided fix. The strictly convex C^(∞) flat-end case remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| behind-first-end-of-game-law-reproduction-1.0.2.zip | 161,226 | `43f5b1997b0e59ab1158e6e05df806ebf1a164307781bc1474b0acb7b4417e31` | [Zenodo](https://zenodo.org/records/25641643/files/behind-first-end-of-game-law-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_behind-first-end-of-game-law.pdf](Jung_2026_behind-first-end-of-game-law.pdf) | 123,726 | `6fb77344e10505a9915862c583f85780cac723acbf28805fb51e3893d48e23fd` | [Zenodo](https://zenodo.org/records/25641643/files/Jung_2026_behind-first-end-of-game-law.pdf?download=1) |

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
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25641643](https://doi.org/10.5281/zenodo.25641643) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25637814](https://doi.org/10.5281/zenodo.25637814) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25634623](https://doi.org/10.5281/zenodo.25634623) |

## Cite

```bibtex
@misc{jung25634622,
  author = {Jung, Henry Chan},
  title = {The Behind-First End-of-Game Law: A Variance Lock, Profile-Dependent Constants, and a Smooth Counterexample},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641643}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
