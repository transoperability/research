# Harmonic-Boundary Scaling of Asymmetric Even-Moment Envelopes: Exact Geometric Threshold Partition and Universal Gap Shape Functions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25469593](https://doi.org/10.5281/zenodo.25469593) · [All versions: 10.5281/zenodo.25469592](https://doi.org/10.5281/zenodo.25469592) · [Zenodo record](https://zenodo.org/records/25469593)

**Keywords:** moment problem, asymmetric support, even moments, harmonic boundary, asymptotic scaling, geometric partition, gap shape function, universal curve, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fix support bounds 0 < L < M with asymmetry ratio ρ:= L/M ∈ (0, 1), and let ε:= d_(harm)(L, M) − d > 0, where d_harm(L,M):= (2LM)/(L+M). Over the feasible variance interval [v_(sat), v_(hi)] for zero-mean laws on [−L, M] with 𝔼_(μ)[|X|] = d and 𝔼_(μ)[X²] = v, we study the exact finite-ε structure and the collapse limit ε ↓ 0 of the two-sided even-moment gap K_(2k)^(max)(L, M, d, v) − K_(2k)^(min)(L, M, d, v) for every integer k ≥ 2. First, we establish exact finite-ε geometric-sum identities expressing the upper envelope on Phases I and III directly as deficits from the upper endpoint K_(hi). Second, we prove that as ε ↓ 0, the total variance width shrinks linearly as w(ε):= v_hi - v_sat = (M(L+M))/(2L)ε + O(ε^2), while the three k-invariant upper-envelope phases partition the unit interval θ:= (v − v_(sat))/w(ε) ∈ [0, 1] in the exact geometric progression (1 − ρ, ρ(1 − ρ), ρ²). Third, we derive the exact continuous dimensionless gap shape function G_(2k)(θ; ρ):= lim_(ε ↓ 0)[K_(2k)^(max)(v(θ)) − K_(2k)^(min)(v(θ))]/[w(ε)M^(2k − 2)] for all k ≥ 2, proving that on Phase I it collapses to a ρ-independent universal curve truncated at θ₁ = 1 − ρ and on Phase II it is strictly affine. All identities, partition laws, and limiting ratios for k ∈ {2, 3, 4, 5} are certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| harmonic-boundary-scaling-asymmetric-even-moment-reproduction-1.0.0.zip | 452,236 | `97ee601141da431640a5a4a889e8129707eb88a4c0dcc0022c54987f1a3056fa` | [Zenodo](https://zenodo.org/records/25469593/files/harmonic-boundary-scaling-asymmetric-even-moment-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_harmonic-boundary-scaling-asymmetric-even-moment.pdf](Jung_2026_harmonic-boundary-scaling-asymmetric-even-moment.pdf) | 277,317 | `2526cc1d24c255a00304a111a895841da3987584d948b5c82715ecc41470f925` | [Zenodo](https://zenodo.org/records/25469593/files/Jung_2026_harmonic-boundary-scaling-asymmetric-even-moment.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_harmonic_boundary_scaling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_harmonic_boundary_scaling.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469593](https://doi.org/10.5281/zenodo.25469593) |

## Cite

```bibtex
@misc{jung25469592,
  author = {Jung, Henry Chan},
  title = {Harmonic-Boundary Scaling of Asymmetric Even-Moment Envelopes: Exact Geometric Threshold Partition and Universal Gap Shape Functions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469593}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
