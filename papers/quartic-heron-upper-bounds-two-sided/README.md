# Quartic Heron Upper Bounds and Two-Sided Newton-Secant Certification for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25413631](https://doi.org/10.5281/zenodo.25413631) · [All versions: 10.5281/zenodo.25413630](https://doi.org/10.5281/zenodo.25413630) · [Zenodo record](https://zenodo.org/records/25413631)

**Keywords:** moment problem, Heron iteration, integer square root, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Exact pure-rational certification of mean–MAD–variance third-moment envelopes on [0, 1] selects a decimal precision k ∈ ℕ such that the integer-square-root bracket of width 10^(−k) around D_ir(R,d,v) certifies both the kink-contact inequality and the right-edge feasibility inequality v > v_(edge)(R, d) on INT_RIGHT (and, by reflection Y ↦ 1 − Y, on INT_LEFT). Previous two-sided Newton–Secant certification replaced the conservative edge-slope bound with the chord-slope upper bound σ_(ub) = min (8Rv − B, 4R(v + v_(newt)) − B) and bracketed v_(edge) inside (v_(rf), v_(newt)), yet retained the linear AM–GM upper bound S_(lin)(R, d, v) = (D_(ir) + R⁴)/(2R²) (relative peak error 2.72%), leaving a 1.3%–2.3% efficiency gap to the exact irrational edge gap. Here we apply a single rational Heron (Newton) step to S_(lin), yielding S_(her)(R, d, v) = R²(x² + 6x + 1)/(4(x + 1)) for x = D_(ir)/R⁴. We prove the exact quartic residual identity S_(her)² − D_(ir) = (D_(ir) − R⁴)⁴/(64R⁸S_(lin)²) > 0, strict global dominance D_ir≤ S_her≤ S_lin with equality uniquely at v = v_(2pt)^(R), and the sharp global peak bound S_(her)(R, d, d²)/R² ≤ 1193/945 (relative error 0.036%, a 75.6× reduction over S_(lin)). Combining S_(her) with the Newton–Secant bracket recovers 99.965%–99.990% of the exact irrational edge gap and 99.985%–100.000% of the exact kink-contact gap without radicals, lowering certified precision from k = 3 to k = 2 on the new witness WIR_HER_DROP_61 ((μ, d, v) = (2/5, 1/5,457/10000)). Every algebraic identity, witness, and negative control is verified by an AST-clean pure-Fraction dual-mode script (15/15 ALL_CHECKS_PASSED, DIFF_BYTES=0).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quartic-heron-upper-bounds-two-sided-reproduction-1.0.0.zip |  | `63a78ec2d49f7d061a4aae25edaaf175d8d2d13502f85c11883d0e93bc31d4b7` | [Zenodo](https://zenodo.org/records/25413631/files/quartic-heron-upper-bounds-two-sided-reproduction-1.0.0.zip?download=1) |
| Jung_2026_quartic-heron-upper-bounds-two-sided.pdf |  | `ba2c03c6bd716d4b3bcfb0bf78862d9a08de41f8374739beaaee77aa0e3f8e60` | [Zenodo](https://zenodo.org/records/25413631/files/Jung_2026_quartic-heron-upper-bounds-two-sided.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_heron_ns.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_heron_ns.py` (-ISB, -ISBO): `SUMMARY: 15/15 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25413631](https://doi.org/10.5281/zenodo.25413631) |

## Cite

```bibtex
@misc{jung25413630,
  author = {Jung, Henry Chan},
  title = {Quartic Heron Upper Bounds and Two-Sided Newton-Secant Certification for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25413631}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
