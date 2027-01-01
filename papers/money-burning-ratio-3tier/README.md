# Exact 2 × 2 Dichotomy and a 3-Tier Lower Bound for the Money-Burning Ratio in Independent Bilateral Trade

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25626416](https://doi.org/10.5281/zenodo.25626416) · [All versions: 10.5281/zenodo.25614855](https://doi.org/10.5281/zenodo.25614855) · [Zenodo record](https://zenodo.org/records/25626416)

**Keywords:** bilateral trade, money burning, weakly budget-balanced, mechanism design, independent values, posted prices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Babaioff, Nisan, and Shaulker (arXiv:2611.05505v1, Table 1, p. 5; PDF p. 6) leave open the exact worst-case money-burning ratio for general dominant-strategy incentive-compatible (DSIC) mechanisms in independent bilateral trade under traders’ utility, establishing only the strict inequality > 1 and the upper bound ≤ 1.355 coming from fixed-price welfare guarantees. We establish three exact results. First, over all 2 × 2 independent distributions with positive strongly budget-balanced optimum, the supremum of the ratio sup_(WBB-DSIC)/sup_(SBB-DSIC) is exactly 4/3 for both traders’ utility and social welfare, via a self-contained 3-block lower-bound construction matching a short AM–GM upper bound. Second, for any five thresholds 0 < b₁ < s₁ < t₁ < s₂ < t₂ < 1, we construct a closed-form 3-tier step allocation rule on [0, 1]² that is monotone, weakly budget balanced (WBB), DSIC, and individually rational (IR), burning zero money on all three seller-low rectangles (s^(′) ≤ b₁ ≤ b^(′)). Third, applying this rule to an equalized 3 × 3 independent prior family at (c, q₂, A) = (151/100,363/1000, 57/50) yields the exact rational lower bound _F_S, F_B _M ∈ WBB-DSIC TU_M(F_S × F_B) _M' ∈ SBB-DSIC TU_M'(F_S × F_B) ≥ (2479411780817)/(1837827712595) ≈ 1.349099137, with a clean rational limit at (c, q₂, A) = (3/2, 4/11, 8/7) and a finite rational prior at M = 10¹⁰ exceeding 1.349 while improving both traders’ utilities simultaneously over the symmetric SBB lottery (details). The remaining gap to 1/β_(*) ≈ 1.355 stays open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| money-burning-ratio-3tier-reproduction-1.0.1.zip | 142,627 | `b1b7c827396a9d5b6c44130c03f8c568a6147fd3104c986da8d1545446cd9b06` | [Zenodo](https://zenodo.org/records/25626416/files/money-burning-ratio-3tier-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_money-burning-ratio-3tier.pdf](Jung_2026_money-burning-ratio-3tier.pdf) | 111,299 | `36000ea75b4bcea0087f49a748d97208eb4424271545246d29c14551864b4f5f` | [Zenodo](https://zenodo.org/records/25626416/files/Jung_2026_money-burning-ratio-3tier.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`BABAIOFF_NISAN_SHAULKER_2611_05505_THEOREMS.lean`, `CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `check_independent_money_burning.py`, `paper.tex`, `verify_babaioff_nisan_shaulker_2611_05505.c`, `verify_babaioff_nisan_shaulker_2611_05505.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BABAIOFF_NISAN_SHAULKER_2611_05505_THEOREMS.lean`: `'BabaioffNisanShaulker2611.thm12_concrete_finite_3x3_witness_beats_1349' does not depend on any axioms`
- `verify_babaioff_nisan_shaulker_2611_05505.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_money_burning.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `verify_babaioff_nisan_shaulker_2611_05505.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626416](https://doi.org/10.5281/zenodo.25626416) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614856](https://doi.org/10.5281/zenodo.25614856) |

## Cite

```bibtex
@misc{jung25614855,
  author = {Jung, Henry Chan},
  title = {Exact 2 × 2 Dichotomy and a 3-Tier Lower Bound for the Money-Burning Ratio in Independent Bilateral Trade},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626416}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
