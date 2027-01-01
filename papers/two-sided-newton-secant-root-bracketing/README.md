# Two-Sided Newton-Secant Root Bracketing and Chord-Slope Precision Bounds for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25878563](https://doi.org/10.5281/zenodo.25878563) · [All versions: 10.5281/zenodo.25413181](https://doi.org/10.5281/zenodo.25413181) · [Zenodo record](https://zenodo.org/records/25878563)

**Keywords:** moment problem, integer square root, rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In exact pure-rational certification of mean–MAD–variance third-moment envelopes on [0, 1], the interior-right branch INT_RIGHT (and, by reflection Y ↦ 1 − Y, the interior-left branch) requires choosing a decimal precision k ∈ ℕ such that the integer-square-root bracket of width 10^(−k) around D_ir(R,d,v) certifies both the kink-contact inequality and the right-edge feasibility inequality v > v_(edge)(R, d). Previous tangent–secant bounds replaced D_ir with the exact AM–GM tangent S_(lin)(R, d, v) and bounded v_(edge) from below by a single closed-form secant root v_(sec)(R, d), while retaining the conservative endpoint-tangent slope 8Rv − B in the edge-gap denominator. Here we first resolve a concavity-direction subtlety: because the edge polynomial P_(edge)(R, d, v) = −4Rv² + Bv + C is strictly concave (∂_(v)²P_(edge) = −8R < 0) and strictly decreasing at v_(sec) across the entire domain u = d/R ∈ (0, 2/3) (proved by exact dimensionless factorization and Bernstein sign certification), a single Newton–Raphson step v_(newt) from v_(sec) lands strictly above v_(edge) rather than below it, with exact quadratic residual P_(edge)(v_(newt)) = −4R(P_(edge)(v_(sec))/P_(edge)^(′)(v_(sec)))² < 0. Pairing v_(sec) with v_(newt) yields a single chord step v_(rf) satisfying d² < v_(sec) < v_(rf) < v_(edge) < v_(newt) < v_(2pt)^(R) on all of u ∈ (0, 2/3), with exact positive residual P_(edge)(v_(rf)) = 4R(v_(rf) − v_(sec))(v_(newt) − v_(rf)) > 0 and explicit bracket-width bound v_(edge) − v_(rf) < v_(newt) − v_(rf) (equal to 177147/34769603000 ≈ 5.095 × 10⁻⁶ at (μ, d) = (2/5, 1/5)). Simultaneously, the upper bound v_(edge) < v_(newt) unlocks the strictly tighter chord-slope denominator min (8Rv − B, 4R(v + v_(newt)) − B) (which equals 4R(v + v_(newt)) − B on the feasible region v > v_(newt)). Across all tested witnesses, the resulting zero-radical edge gap g_(edge)^(ns) recovers 97.7%–98.7% of the exact irrational gap s_edge-D_ir, gaining up to +30.2% over the prior tangent–secant bound and lowering certified precision from k = 3 to k = 2 on the witness WIR_EDGE_DROP_60. Every algebraic identity, full-domain Bernstein certificate, witness, and negative control is verified by an AST-clean pure-Fraction dual-mode script (16/16 ALL_CHECKS_PASSED, DIFF_BYTES=0).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-sided-newton-secant-root-bracketing.pdf](Jung_2026_two-sided-newton-secant-root-bracketing.pdf) | 167,049 | `b617267730a20ec4b8100f2bd82b3de7d382a2b10d9085f304b36e690e714f84` | [Zenodo](https://zenodo.org/records/25878563/files/Jung_2026_two-sided-newton-secant-root-bracketing.pdf?download=1) |
| two-sided-newton-secant-root-bracketing-reproduction-1.0.1.zip | 201,477 | `3f0e31370288eb93a8c2d5cb7a2de08ccf92c4c9cc4d4c73e7d2cb8c716115e8` | [Zenodo](https://zenodo.org/records/25878563/files/two-sided-newton-secant-root-bracketing-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_newton_secant.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_newton_secant.py` (-ISB, -ISBO): `SUMMARY: 16/16 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25878563](https://doi.org/10.5281/zenodo.25878563) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25413182](https://doi.org/10.5281/zenodo.25413182) |

## Cite

```bibtex
@misc{jung25413181,
  author = {Jung, Henry Chan},
  title = {Two-Sided Newton-Secant Root Bracketing and Chord-Slope Precision Bounds for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25878563}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
