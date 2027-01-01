# Three-Regime Amplitude Phase Structure of the Critical-Exponent Peak Variance Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25471564](https://doi.org/10.5281/zenodo.25471564) · [All versions: 10.5281/zenodo.25471563](https://doi.org/10.5281/zenodo.25471563) · [Zenodo record](https://zenodo.org/records/25471564)

**Keywords:** moment problem, asymmetric support, even moments, peak scaling, stretched exponential, non-monotonicity without overshoot, three-regime phase structure, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let c(m):= m(θ_(m)^(*))² ∈ [1/2, 1) denote the strictly increasing scaled peak variance of the universal Phase I even-moment gap shape, where θ_(m)^(*) ∈ (0, 1) solves F(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 for real m ≥ 2. For the critical-exponent shifted family g_β(m):= (1 + β e^-√(m))c(m) (β ≥ 0), every amplitude is asymptotically subcritical (g_(β)(m) → 1⁻ and g_(β)^(′)(m) > 0 for large m). However, we prove that its finite-m monotonicity threshold β_(mono)^(*):= inf_(m ≥ 2, E(m) < 0)B_(d)(m) ≈ 2.95352 (attained near m = 12.98) and its finite-m overshoot threshold β_(over)^(*):= inf_(m ≥ 2)B(m) ≈ 3.10770 (attained near m = 8.28) are strictly separated: β_(mono)^(*) < β_(over)^(*). This produces an unexpected three-regime phase structure: (I) for β ≤ β_(mono)^(*), g_(β) is globally strictly increasing and bounded below 1; (II) for β_(mono)^(*) < β ≤ β_(over)^(*), g_(β) exhibits non-monotonicity without overshoot (it rises, dips to a local minimum, and climbs back to 1⁻ while remaining strictly below 1 everywhere); (III) for β > β_(over)^(*), g_(β) overshoots 1, drops back below 1, attains a local minimum below 1, and recovers to 1⁻. Pure-stdlib exact rational arithmetic at perfect-square nodes m = n² certifies all three regimes explicitly at β = 29/10, β = 3, and β = 7/2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| three-regime-amplitude-phase-structure-critical-reproduction-1.0.0.zip | 371,527 | `d3f83ae9e254e190d670cf3e3c3da97c50cc466cf804af89ef2d5e5aed9e3c17` | [Zenodo](https://zenodo.org/records/25471564/files/three-regime-amplitude-phase-structure-critical-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_three-regime-amplitude-phase-structure-critical.pdf](Jung_2026_three-regime-amplitude-phase-structure-critical.pdf) | 234,944 | `143696b790b4a5fdc2d3168bf2a536edd806d671230e8f6c6ead534867d4256e` | [Zenodo](https://zenodo.org/records/25471564/files/Jung_2026_three-regime-amplitude-phase-structure-critical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_three_regime_threshold.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_three_regime_threshold.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25471564](https://doi.org/10.5281/zenodo.25471564) |

## Cite

```bibtex
@misc{jung25471563,
  author = {Jung, Henry Chan},
  title = {Three-Regime Amplitude Phase Structure of the Critical-Exponent Peak Variance Family},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25471564}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
