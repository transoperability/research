# Closed-Form Operating-Window Optima for Compensated LGADs under Exponential Removal

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25664218](https://doi.org/10.5281/zenodo.25664218) · [All versions: 10.5281/zenodo.25615066](https://doi.org/10.5281/zenodo.25615066) · [Zenodo record](https://zenodo.org/records/25664218)

**Keywords:** compensated LGAD, acceptor removal, donor removal, operating window, radiation hardness, silicon detectors, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the analytical dose-optimization problem for compensated low-gain avalanche detectors (LGADs) within the Section 3 uniform exponential removal model of Galletto et al. (JINST 21, 2026, C08012; arXiv:2612.36960v1), building on the compensated design of Sola et al. (NIM A 1040, 2022, 167232) and measured donor-to-acceptor removal ratios k = c_(D)/c_(A) ≈ 2 (Fondacci et al., arXiv:2505.05632). Whereas Galletto et al. normalize N_(eff)(0) = 1 in their Eq. (3.1) and describe a three-stage operating strategy qualitatively, we formalize an explicit normalized operating-window assumption in which the peak effective doping is capped at N_(pk) = 1 and the useful window spans [r, 1] with initial value N(1) = r ∈ (0, 1) (in survival variable u = e^(−c_(A)Φ)). For every k > 1, a one-line monotonicity argument shows that the maximum end-of-life fluence is achieved uniquely when the peak cap N_(pk) = 1 is saturated, reducing all (k, r) curves to the universal normalized profile f_(k)(w) = (kw − w^(k))/(k − 1). For k = 2, we obtain an exact closed-form optimum in terms of σ = √(1 - r): A^(*) = 2(1 + σ), D^(*) = (1 + σ)², t^(*) = 1/(1 + σ), and u_(end)^(*) = (1 − σ)/(1 + σ), satisfying the Vieta compression law u_(end)^(*)D^(*) = r. At r = 3/4, this recovers the curve A^(*) = 3, D^(*) = 9/4 already drawn in Figure 1 of Galletto et al. and yields a model fluence gain Φ^(*)/Φ_(std) = ln 3/ln (4/3) ≈ 3.82 relative to a standard LGAD with the same c_(A) (for comparison, the 2D TCAD study in Table 1 of Galletto et al. reports 1.64× for k = 2 and 2.57× for k = 1.25 against a carbonated standard LGAD). We also record exact rational brackets for k ∈ {5/4, 3/2, 3}, the doping-ceiling gap u_(end)^(*) − r/A^(*), and Scenario 1 (k < 1) type-inversion witnesses. All model results are separated from the 2D TCAD simulations of Section 4 of Galletto et al. and are independently checked by exact rational Python scripts and cleared-denominator Lean 4 integer identities.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_closed-form-operating-window-optima-compensated.pdf |  | `8d856596fbd7977fbf44bfb512d53f02b4f6044e7e3d7360a35e249c0a11d118` | [Zenodo](https://zenodo.org/records/25664218/files/Jung_2026_closed-form-operating-window-optima-compensated.pdf?download=1) |
| closed-form-operating-window-optima-compensated-reproduction-1.0.3.zip |  | `46ec449129de812ebad5f26273bc32b402f4e674768ada162f5f3ef0f86a46c9` | [Zenodo](https://zenodo.org/records/25664218/files/closed-form-operating-window-optima-compensated-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `CompensatedLGADWindow.lean`, `README.md`, `SHA256SUMS`, `check_independent_compensated_lgad_window.py`, `compensated_lgad_window_checks.py`, `compensated_lgad_window_replay.py`, `main.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CompensatedLGADWindow.lean`: `'CompensatedLGADWindow.thm4_k54_bracket_k_chain_and_scenario1' does not depend on any axioms`
- `check_independent_compensated_lgad_window.py` (-ISB, -ISBO): `ALL PASS`
- `compensated_lgad_window_checks.py` (-ISB, -ISBO): `OVERALL_VERDICT: PASS`
- `compensated_lgad_window_replay.py` (-ISB, -ISBO): `CANONICAL_DIGEST: de36ece0b0d4810283d449d504891bac8d3b847bfc6b874bf33d8ea29a14c1d5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25664218](https://doi.org/10.5281/zenodo.25664218) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25627246](https://doi.org/10.5281/zenodo.25627246) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615067](https://doi.org/10.5281/zenodo.25615067) |

## Cite

```bibtex
@misc{jung25615066,
  author = {Jung, Henry Chan},
  title = {Closed-Form Operating-Window Optima for Compensated LGADs under Exponential Removal},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25664218}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
