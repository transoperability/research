# Harmonic-Boundary Scaling of Asymmetric Even-Moment Envelopes: Exact Geometric Threshold Partition and Universal Gap Shape Functions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25818327](https://doi.org/10.5281/zenodo.25818327) · [All versions: 10.5281/zenodo.25469592](https://doi.org/10.5281/zenodo.25469592) · [Zenodo record](https://zenodo.org/records/25818327)

**Keywords:** moment problem, asymmetric support, even moments, harmonic boundary, asymptotic scaling, geometric partition, gap shape function, universal curve, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fix support bounds 0 < L < M with asymmetry ratio ρ:= L/M ∈ (0, 1), and let ε:= d_(harm)(L, M) − d > 0, where d_harm(L,M):= (2LM)/(L+M). Over the feasible variance interval [v_(sat), v_(hi)] for zero-mean laws on [−L, M] with 𝔼_(μ)[|X|] = d and 𝔼_(μ)[X²] = v, we study the exact finite-ε structure and the collapse limit ε ↓ 0 of the two-sided even-moment gap K_(2k)^(max)(L, M, d, v) − K_(2k)^(min)(L, M, d, v) for every integer k ≥ 2, conditional on the explicit three-phase upper-envelope and lower-envelope formulas stated in Section 1. First, we establish exact finite-ε geometric-sum identities expressing the upper envelope on Phases I and III directly as deficits from the upper endpoint K_(hi). Second, we prove that as ε ↓ 0, the total variance width shrinks linearly as w(ε):= v_hi - v_sat = (M(L+M))/(2L)ε + O(ε^2), while the three k-invariant upper-envelope phases partition the unit interval θ:= (v − v_(sat))/w(ε) ∈ [0, 1] in the exact geometric progression (1 − ρ, ρ(1 − ρ), ρ²). Third, we derive the exact continuous dimensionless gap shape function G_(2k)(θ; ρ):= lim_(ε ↓ 0)[K_(2k)^(max)(v(θ)) − K_(2k)^(min)(v(θ))]/[w(ε)M^(2k − 2)] for all k ≥ 2, proving that on Phase I it collapses to a ρ-independent universal curve truncated at θ₁ = 1 − ρ and on Phase II it is exactly affine (the slope g₂ − g₁ changes sign with ρ and vanishes for k = 2 at = (√(7)-1)/3). The finite-ε deficit identities are checked in exact rational arithmetic at six rational points for k ∈ {2, 3, 4, 5}; the partition ratios and gap limits are checked against the closed forms at ρ ∈ {2/5, 1/3} (partition) and ρ = 2/5 (gap), ε = 10⁻⁵, within tolerances 10⁻⁴ and 10⁻³. The script does not certify optimality of the extremal laws or the limits for general k, ρ, θ; those rest on the proofs. Keywords: moment problem, asymmetric support, even moments, harmonic boundary, asymptotic scaling, geometric partition, gap shape function, universal curve, B2AGI, Transoperability, Theory of Transoperability, ToT

Open question. Phase-transition curve for the global peak (k ≥ 3). Determine the exact critical asymmetry ratio ρ_(k)^(*) above which the global peak of G_(2k)(⋅; ρ) leaves Phase I for each k ≥ 3, and whether a constant Phase II bridge (g₁ = g₂) occurs at ρ = ρ_(k)^(*) as in the k = 2 case.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_harmonic-boundary-scaling-asymmetric-even-moment.pdf |  | `184d2a4d39946e0fa041ebfbe2538cf6a61f6a493d0a36df2e72f5c8492772a4` | [Zenodo](https://zenodo.org/records/25818327/files/Jung_2026_harmonic-boundary-scaling-asymmetric-even-moment.pdf?download=1) |
| harmonic-boundary-scaling-asymmetric-even-moment-reproduction-1.0.1.zip |  | `aaef1372397c785972d5cbabc81d8cbe476e4432090e3d3a944d9bc9f82ac441` | [Zenodo](https://zenodo.org/records/25818327/files/harmonic-boundary-scaling-asymmetric-even-moment-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_harmonic_boundary_scaling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_harmonic_boundary_scaling.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25818327](https://doi.org/10.5281/zenodo.25818327) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469593](https://doi.org/10.5281/zenodo.25469593) |

## Cite

```bibtex
@misc{jung25469592,
  author = {Jung, Henry Chan},
  title = {Harmonic-Boundary Scaling of Asymmetric Even-Moment Envelopes: Exact Geometric Threshold Partition and Universal Gap Shape Functions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818327}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
