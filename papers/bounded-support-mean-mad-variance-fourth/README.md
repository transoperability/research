# Sharp Fourth-Moment Envelopes for Bounded Mean–MAD–Variance Laws

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25693436](https://doi.org/10.5281/zenodo.25693436) · [All versions: 10.5281/zenodo.25623328](https://doi.org/10.5281/zenodo.25623328) · [Zenodo record](https://zenodo.org/records/25693436)

**Keywords:** fourth central moment, mean absolute deviation, bounded support, Khintchine unimodality, semivariance envelope, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a random variable Y ∈ [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|], and variance v = 𝔼[(Y − μ)²], this note pairs two restated symmetric-branch quartic–quadratic bounds from (Theorems 1 and 2(1), related to the global bounds in) with two new contributions: an explicit support-clipped fourth-moment upper bound driven by the semivariance envelope 𝒰_(SV) of (combined with the symmetric majorant U₄^(sym) of into a strictly stronger minimum bound), and a Khintchine unimodal separation analysis. Specifically, the interior floor inf μ₄(Y) = v³/d² holds whenever v/d ≤ min (μ, 1 − μ) and v ≥ d² (attained on {μ − v/d, μ, μ + v/d}), and in the symmetric case μ = (1)/(2) the exact upper certificate yields sup μ₄(Y) = a + cd + ev on {−R, −x, x, R} with x = (Rd − v)/(R − d) for every feasible (d, v) with 0 < d < R (with the degenerate case d = R yielding μ₄ = R⁴). Writing m = min (L, R) and M = max (L, R), support clipping gives μ₄(Y) ≤ min {m²v + (M² − m²)𝒰_(SV)(μ, d, v), U₄^(sym)(M, d, v)} ≤ M²v (not claimed sharp for μ ≠ (1)/(2)). Under μ-unimodality via Khintchine’s representation Y = μ + UX (U ∼ Unif[0, 1], d > 0, with 4d² ≤ 3v necessary for feasibility), μ_4(Y) = (1)/(5)E[X^4] for X with (𝔼[X], 𝔼[|X|], 𝔼[X²]) = (0, 2d, 3v). At ((1)/(2),(1)/(5),(1)/(16)), the unimodal infimum is (27)/(20)× the general MMV infimum, while the general MMV supremum is (65)/(47)× the unimodal supremum; at ((1)/(2),(1)/(4),(1)/(12)), μ-unimodality collapses uniquely to Unif[0, 1] (μ_4 = (1)/(80)), with ratio (27)/(20)× lower (unimodal/general) and (35)/(27)× upper (general/unimodal).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bounded-support-mean-mad-variance-fourth.pdf |  | `d8e726c4d451b52664a42c0120f9cff7db80924c9ff0a5e46651bb5ca4a52ee5` | [Zenodo](https://zenodo.org/records/25693436/files/Jung_2026_bounded-support-mean-mad-variance-fourth.pdf?download=1) |
| bounded-support-mean-mad-variance-fourth-reproduction-1.0.4.zip |  | `882b1c5d0f502eb53e22429756297b811e19ac05a4309a3d38099b5ed33fabe1` | [Zenodo](https://zenodo.org/records/25693436/files/bounded-support-mean-mad-variance-fourth-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_fourth_moment_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_fourth_moment_envelopes.py` (-ISB, -ISBO): `FACTORISATIONS_EXACT CLIPPING_SQUARES_EXACT BOUNDARY_UNI_73_45 ORDER_P_2_TO_6_EXACT`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25693436](https://doi.org/10.5281/zenodo.25693436) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25675867](https://doi.org/10.5281/zenodo.25675867) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25669013](https://doi.org/10.5281/zenodo.25669013) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623329](https://doi.org/10.5281/zenodo.25623329) |

## Cite

```bibtex
@misc{jung25623328,
  author = {Jung, Henry Chan},
  title = {Sharp Fourth-Moment Envelopes for Bounded Mean–MAD–Variance Laws},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25693436}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
