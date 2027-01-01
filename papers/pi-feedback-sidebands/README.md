# Sideband Identities, Delay Correction, and Gain Limits for a Main Cavity Under Digital I/Q PI Feedback

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25586689](https://doi.org/10.5281/zenodo.25586689) · [All versions: 10.5281/zenodo.25586688](https://doi.org/10.5281/zenodo.25586688) · [Zenodo record](https://zenodo.org/records/25586689)

**Keywords:** double-rf storage ring, PI feedback, Robinson sidebands, loop delay, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In double-rf storage rings with digital I/Q proportional–integral (PI) feedback on the main cavity (MC), Liang et al. (arXiv:2612.34019, Eqs. (7), (10), (12), (13)) report that raising the proportional gain K_(p) at fixed integral gain K_(i) = 0.07 first destabilizes and then restabilizes the mode-zero beam motion, explaining the trend qualitatively from numerical sideband plots. Starting from their exact discrete closed-loop impedance, we derive a reduced baseband model (narrow-band Lorentzian, 1/(1 − e^(ixT_(s))) ≈ i/(xT_(s)), unit averaging filter, zero loop delay, and G = 1 + K_(p) + K_(i)/2) that yields four explicit identities for the MC-only resistive sideband difference Re Z(+ω_(s)) − Re Z(−ω_(s)) at the single-rf reference synchrotron frequency ω_(s, ref): (i) a factored Robinson asymmetry vanishing at K_(i, crit) = ω_(s)²T_(s)/σ independently of K_(p) and R_(L) in the delay-free limit, together with the explicit first-order delay correction K_(i, crit)(K_(p)) ≈ K_(i, crit)(0)(1 − K_(p)ω_(1/2)τ_(eff)) (τ_(eff) ∈ [2.0, 2.4] μs, matching the full Eq. (13) to 0.03% and removing the sign change above K_(p) ≈ 29–35); (ii) the resonant integral gain K_(i, res) = ω_(s)(ω_(s) + dr)T_(s)/σ (giving 1.472 × 10⁻² for HALF superconducting cavities, near the Fig. 6 setting (2, 0.015)) and an exact quartic derivative numerator predicting the asymmetry peak at K_(p) ∈ (8, 9) when K_(i) = 0.07; (iii) exact rational ratios from Table I contrasting the classical zero-phase-margin delay estimate Q_(L)/(2f_(rf)τ) against the π/4 phase-margin estimate Q_(L)/(4f_(rf)τ) (1.68 NC, 27.5 SC); and (iv) a pure-proportional residual-phase flip at s_(crit) = −110/357 (reduced) versus −0.24 to −0.25 (full model), both inside the Pythagorean bracket (−5/13, −20/101). All polynomial identities and rational brackets are formally checked over ℤ in Lean 4 and replayed by three standalone pure-Python scripts. Growth rates, harmonic-cavity contributions, double-well equilibria, and full stability boundaries lie outside this MC-only sideband analysis.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pi-feedback-sidebands.pdf |  | `e76607e605d4d07b766ce6f45edd03444ff9ab165a738163ca2d6b8dd8ddb160` | [Zenodo](https://zenodo.org/records/25586689/files/Jung_2026_pi-feedback-sidebands.pdf?download=1) |
| pi-feedback-sidebands-reproduction-1.0.0.zip |  | `da3928be2d097b1420ff7e1a105eea45742b4c58b290dfe89151ee5328cfe1bf` | [Zenodo](https://zenodo.org/records/25586689/files/pi-feedback-sidebands-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `PiFeedbackSidebands.lean`, `README.md`, `SHA256SUMS`, `check_independent_pi_feedback_sidebands.py`, `main.tex`, `pi_feedback_sideband_checks.py`, `pi_feedback_sideband_replay.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PiFeedbackSidebands.lean`: `'PiFeedbackSidebands.thm4b_pythagorean_phase_flip_bracket' does not depend on any axioms`
- `check_independent_pi_feedback_sidebands.py` (-ISB, -ISBO): `RESULT ALL PASS`
- `pi_feedback_sideband_checks.py` (-ISB, -ISBO): `VALUE_SUMMARY=16/16_GATES_PASS`
- `pi_feedback_sideband_replay.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 0e92d40c03e40a7023b55855050b4c18ff3e628e469a931acdcb13b1c463a3b4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25586689](https://doi.org/10.5281/zenodo.25586689) |

## Cite

```bibtex
@misc{jung25586688,
  author = {Jung, Henry Chan},
  title = {Sideband Identities, Delay Correction, and Gain Limits for a Main Cavity Under Digital I/Q PI Feedback},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25586689}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
