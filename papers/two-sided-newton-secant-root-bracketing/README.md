# Two-Sided Newton-Secant Root Bracketing and Chord-Slope Precision Bounds for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25413182](https://doi.org/10.5281/zenodo.25413182) · [All versions: 10.5281/zenodo.25413181](https://doi.org/10.5281/zenodo.25413181) · [Zenodo record](https://zenodo.org/records/25413182)

**Keywords:** moment problem, integer square root, rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In exact pure-rational certification of mean–MAD–variance third-moment envelopes on [0, 1], the interior-right branch INT_RIGHT (and, by reflection Y ↦ 1 − Y, the interior-left branch) requires choosing a decimal precision k ∈ ℕ such that the integer-square-root bracket of width 10^(−k) around D_ir(R,d,v) certifies both the kink-contact inequality and the right-edge feasibility inequality v > v_(edge)(R, d). Previous tangent–secant bounds replaced D_ir with the exact AM–GM tangent S_(lin)(R, d, v) and bounded v_(edge) from below by a single closed-form secant root v_(sec)(R, d), while retaining the conservative endpoint-tangent slope 8Rv − B in the edge-gap denominator. Here we first resolve a concavity-direction subtlety: because the edge polynomial P_(edge)(R, d, v) = −4Rv² + Bv + C is strictly concave (∂_(v)²P_(edge) = −8R < 0) and strictly decreasing near its positive root, a single Newton–Raphson step v_(newt) from v_(sec) lands strictly above v_(edge) rather than below it, with exact quadratic residual P_(edge)(v_(newt)) = −4R(P_(edge)(v_(sec))/P_(edge)^(′)(v_(sec)))² < 0. Pairing v_(sec) with v_(newt) yields a single chord step v_(rf) satisfying d² < v_(sec) < v_(rf) < v_(edge) < v_(newt) < v_(2pt)^(R) with exact positive residual P_(edge)(v_(rf)) = 4R(v_(rf) − v_(sec))(v_(newt) − v_(rf)) > 0 and cubic error contraction. Simultaneously, the upper bound v_(edge) < v_(newt) unlocks the strictly tighter chord-slope denominator min (8Rv − B, 4R(v + v_(newt)) − B). Across all tested witnesses, the resulting zero-radical edge gap g_(edge)^(ns) recovers 97.7%–98.7% of the exact irrational gap s_edge-D_ir, gaining up to +30.2% over the prior tangent–secant bound and lowering certified precision from k = 3 to k = 2 on a new witness WIR_EDGE_DROP_60. Every algebraic identity, witness, and negative control is verified by an AST-clean pure-Fraction dual-mode script (14/14 ALL_CHECKS_PASSED, DIFF_BYTES=0).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-sided-newton-secant-root-bracketing.pdf](Jung_2026_two-sided-newton-secant-root-bracketing.pdf) | 156,722 | `e92b1c3be9c547e5f8e159a90c76c34d7dd319e8621e0863e133be43b4ba102e` | [Zenodo](https://zenodo.org/records/25413182/files/Jung_2026_two-sided-newton-secant-root-bracketing.pdf?download=1) |
| two-sided-newton-secant-root-bracketing-reproduction-1.0.0.zip | 188,236 | `1279068c78dfef4befb91594ebc4b791bdb71a4ef0af20249a526d0b8cc9ed8c` | [Zenodo](https://zenodo.org/records/25413182/files/two-sided-newton-secant-root-bracketing-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_newton_secant.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_newton_secant.py` (-ISB, -ISBO): `SUMMARY: 14/14 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25413182](https://doi.org/10.5281/zenodo.25413182) |

## Cite

```bibtex
@misc{jung25413181,
  author = {Jung, Henry Chan},
  title = {Two-Sided Newton-Secant Root Bracketing and Chord-Slope Precision Bounds for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25413182}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
