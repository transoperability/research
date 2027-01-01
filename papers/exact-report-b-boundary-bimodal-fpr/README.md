# Exact second arc of the Report-B evaluation-ambiguity boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25874139](https://doi.org/10.5281/zenodo.25874139) · [All versions: 10.5281/zenodo.25836265](https://doi.org/10.5281/zenodo.25836265) · [Zenodo record](https://zenodo.org/records/25874139)

**Keywords:** AI control, evaluation ambiguity, false positive rate cap, martingale optimization, Bayes tower identity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ho (arXiv:2612.48776v1) derives scaling laws for evaluation ambiguity in AI control, leaving open the single-audit Report-B upper boundary U_(B)(l) below l = 1/3, sharper multi-audit additive gaps Δ_(B), low-FPR Report-A gaps Δ_(A), and multi-harm protocols under a run-level false-positive-rate (FPR) cap β ∈ (0, 1]. We prove four results within Ho’s model. (1) For single-audit Report-B (k = β = 1), Lagrange optimality yields an integrable polynomial orbit giving the exact rational arc U_B(l)=(l(2-3l))/(1-l) on [l₂⁻, 1/3] (with l₂⁻ = l₂(a₂^(*)) ≈ 0.2571), plus certified sign-change boxes for F_(N)^(*) − F_(N + 1)^(*), N = 2, …, 5. (2) For multi-audit Report-B (x = m/k → ∞), martingale optimization raises the uniform-in-k lower bound to > 0.05655β, and a non-clairvoyant two-stage Poisson construction proves liminf_x→∞Δ_B(m,k,β)≥β[(3-2√(2))-(4-5/√(2))k^k e^-k(k+1)], beating Ho’s baseline from k ≥ 3 and approaching 3.466× as k → ∞. (3) For Report-A under no advance warning and per-step marginal matching, liminf_(k → ∞)liminf_(x → ∞)Δ_(A)(m, k, β) ≥ max {β(1 − β), β/4}, matching 1/4 at β = 1 and reaching 5.828× Ho’s baseline as β → 0⁺. (4) For multi-harm protocols, Γ_(d)^(FPR)(β) ≤ β⁻¹Γ_(d)^(uncon), and an ℱ₀-measurable gate with equal expected calibrated score sums on both branches is independent of the harm indicator.

Open question. Matching upper envelope for Report-A under FPR cap β. Theorem (in the paper) establishes the bimodal lower bound max {β(1 − β), β/4} under no advance warning and per-step marginal matching; finding the matching upper envelope for general β ∈ (0, 1) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-report-b-boundary-bimodal-fpr.pdf](Jung_2026_exact-report-b-boundary-bimodal-fpr.pdf) | 138,674 | `fc1a057fefd6cdff5b607d8e093b3a5ada3dc15fd700c1489720c9511a29ae0c` | [Zenodo](https://zenodo.org/records/25874139/files/Jung_2026_exact-report-b-boundary-bimodal-fpr.pdf?download=1) |
| exact-report-b-boundary-bimodal-fpr-reproduction-1.0.3.zip | 171,651 | `b2d589e364f26a11cc5c118ccdd0822f7444304e9b7799209c5ac373a8d7f3ce` | [Zenodo](https://zenodo.org/records/25874139/files/exact-report-b-boundary-bimodal-fpr-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `ho_2612_48776_ai_control_formal.lean`, `paper.tex`, `verify_ho_2612_48776_ai_control.c`, `verify_ho_2612_48776_ai_control.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ho_2612_48776_ai_control_formal.lean`: `'Ho261248776AIControl.thm_22_zero_gate_amplification' does not depend on any axioms`
- `verify_ho_2612_48776_ai_control.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_ho_2612_48776_ai_control.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25874139](https://doi.org/10.5281/zenodo.25874139) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25861634](https://doi.org/10.5281/zenodo.25861634) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25857362](https://doi.org/10.5281/zenodo.25857362) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25836266](https://doi.org/10.5281/zenodo.25836266) |

## Cite

```bibtex
@misc{jung25836265,
  author = {Jung, Henry Chan},
  title = {Exact second arc of the Report-B evaluation-ambiguity boundary},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25874139}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
