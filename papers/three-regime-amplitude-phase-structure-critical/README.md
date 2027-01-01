# Three-Regime Amplitude Phase Structure of the Critical-Exponent Peak Variance Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25818709](https://doi.org/10.5281/zenodo.25818709) · [All versions: 10.5281/zenodo.25471563](https://doi.org/10.5281/zenodo.25471563) · [Zenodo record](https://zenodo.org/records/25818709)

**Keywords:** moment problem, asymmetric support, even moments, peak scaling, stretched exponential, non-monotonicity without overshoot, three-regime phase structure, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let c(m):= m(θ_(m)^(*))² ∈ [1/2, 1) denote the scaled peak variance associated with the unique positive root θ_(m)^(*) ∈ (0, 1) of F(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 for real m ≥ 2. Taking the Phase I properties of c as standing premises (c strictly increasing, c(2) = 1/2, lim_(m → ∞)c(m) = 1, 1-c(m)∼ e^-1/2(1+√(m))e^-√(m), and c'(m)∼ (1)/(2)e^-1/2e^-√(m)), we study the one-parameter shifted family g_β(m):= (1 + β e^-√(m))c(m) (β ≥ 0). Every amplitude is asymptotically subcritical (g_(β)(m) → 1⁻ and g_(β)^(′)(m) > 0 for large m). However, we prove that its finite-m monotonicity threshold β_(mono)^(*):= inf_(m ≥ 2, E(m) < 0)B_(d)(m) ≈ 2.95352 (numerically near m = 12.98) and its finite-m overshoot threshold β_(over)^(*):= inf_(m ≥ 2)B(m) ≈ 3.10770 (numerically near m = 8.28) are strictly separated: β_(mono)^(*) < β_(over)^(*). This produces a three-regime phase structure: (I) for 0 ≤ β ≤ β_(mono)^(*), g_(β) is non-decreasing (and strictly increasing for β < β_(mono)^(*)) and strictly below 1; (II) for β_(mono)^(*) < β ≤ β_(over)^(*), g_(β)(m) ≤ 1 everywhere, with equality only possible at β = β_(over)^(*) (attained at a global minimizer m_(*) ≈ 8.28 of B), yet g_(β) strictly decreases somewhere before recovering to 1⁻; (III) for β > β_(over)^(*), there exist m₁ < m₂ < m₃ < m₄ with g_(β)(m₁) > 1 > g_(β)(m₂) > g_(β)(m₃) < g_(β)(m₄) < 1 and lim_(m → ∞)g_(β)(m) = 1⁻. Pure-stdlib exact rational arithmetic verifies nodal signatures at the eight perfect-square nodes m = n² (n ∈ {2, 3, 4, 5, 6, 7, 8, 10}) for β = 29/10, β = 3, and β = 7/2; rigorous global interval certification of B and B_(d) over [2, ∞) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| three-regime-amplitude-phase-structure-critical-reproduction-1.0.1.zip |  | `8a0ed0ab0b15ab3feca54a049944ecad35fde30f105597299570864496aadc0a` | [Zenodo](https://zenodo.org/records/25818709/files/three-regime-amplitude-phase-structure-critical-reproduction-1.0.1.zip?download=1) |
| Jung_2026_three-regime-amplitude-phase-structure-critical.pdf |  | `0c3e1dd5ee70d6b3cffc02167da519efd515a7f4d16f1794370ae5c17ae09d51` | [Zenodo](https://zenodo.org/records/25818709/files/Jung_2026_three-regime-amplitude-phase-structure-critical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_three_regime_threshold.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_three_regime_threshold.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25818709](https://doi.org/10.5281/zenodo.25818709) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25471564](https://doi.org/10.5281/zenodo.25471564) |

## Cite

```bibtex
@misc{jung25471563,
  author = {Jung, Henry Chan},
  title = {Three-Regime Amplitude Phase Structure of the Critical-Exponent Peak Variance Family},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818709}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
