# Money burning can raise traders' utility by a factor approaching 4/3 under independent values

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25620363](https://doi.org/10.5281/zenodo.25620363) · [All versions: 10.5281/zenodo.25614577](https://doi.org/10.5281/zenodo.25614577) · [Zenodo record](https://zenodo.org/records/25620363)

**Keywords:** bilateral trade, money burning, weak budget balance, dominant-strategy incentive compatibility, traders' utility, independent valuations, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In single-item bilateral trade with independent private valuations, Babaioff, Nisan, and Shaulker (arXiv:2611.05505v1) showed that for randomized dominant-strategy incentive-compatible (DSIC), ex-post individually rational (IR) mechanisms, allowing weak budget balance (WBB, i.e., money burning) yields a ratio R_(TU)^(indep) strictly greater than 1 and at most approximately 1.355 relative to strongly budget-balanced (SBB) mechanisms, leaving the exact ratio open. We construct an explicit one-parameter family of randomized continuum-DSIC, ex-post IR, ex-post WBB mechanisms M_(N) (for every integer N ≥ 2) together with a 2 × 2 independent prior on {0, N² + 1} × {N², N⁶}. We prove that M_(N) achieves scaled expected traders’ utility W(N) = 4N⁷ − N⁶ + N⁵ − 2N³ while every posted-price (hence every SBB-DSIC) mechanism achieves at most S(N) = 3N⁷ + N⁵ − N³ on the same prior, with equality at price p = N². Consequently, W(N)/S(N) = 4/3 − (3N³ + N² + 2)/(3(3N⁴ + N² − 1)) > 4/3 − 1/(2N) for all N ≥ 2, establishing the unconditional lower bound R_(TU)^(indep) ≥ 4/3. The constant 4/3 is approached as N → ∞ and is not attained by any finite member of the family; the interval [4/3, 1.355] remains open. All mechanism axioms, closed-form identities, and rational inequalities are verified by exact integer/rational Python and ISO C99 programs and a standalone Lean 4 formalization using only the standard Init library.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| money-burning-bilateral-trade-reproduction-1.0.1.zip |  | `1d347e6cea77c204552ec8208446c0943319facd64ca9297c6f5a46da2854f41` | [Zenodo](https://zenodo.org/records/25620363/files/money-burning-bilateral-trade-reproduction-1.0.1.zip?download=1) |
| Jung_2026_money-burning-bilateral-trade.pdf |  | `c07db8e86750e47551c4a35ed9a8206ce5b3e44df6a8eb943c89e412dd659ff2` | [Zenodo](https://zenodo.org/records/25620363/files/Jung_2026_money-burning-bilateral-trade.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `MoneyBurningBilateralTrade.lean`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_exact.c`, `verify_exact.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MoneyBurningBilateralTrade.lean`: `'MoneyBurningBilateralTrade.concrete_witness_n10002_gt_13333_10000' depends on axioms: [propext, Quot.sound]`
- `verify_exact.c` (-O0, -O3): `STATUS: PASS_ALL`
- `verify_exact.py` (-ISB, -ISBO): `STATUS: PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25620363](https://doi.org/10.5281/zenodo.25620363) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614578](https://doi.org/10.5281/zenodo.25614578) |

## Cite

```bibtex
@misc{jung25614577,
  author = {Jung, Henry Chan},
  title = {Money burning can raise traders' utility by a factor approaching 4/3 under independent values},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620363}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
