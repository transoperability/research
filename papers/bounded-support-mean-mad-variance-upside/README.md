# Bounded-Support Mean–MAD–Variance Upside-Cubic Envelopes: Exact Quadratic Certificates, Support Clipping, and the 2× / 9/2× Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25672991](https://doi.org/10.5281/zenodo.25672991) · [All versions: 10.5281/zenodo.25397773](https://doi.org/10.5281/zenodo.25397773) · [Zenodo record](https://zenodo.org/records/25672991)

**Keywords:** mean-MAD-variance, upside-cubic risk, exact rational certificates, unimodal separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the sharp lower envelope in closed form and the sharp upper envelope via a one-variable maximum for the one-sided third central moment (upside-cubic risk) κ₊³(Y) = 𝔼[(Y − μ)₊³] over all distributions supported on [0, 1] with prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = σ² = 𝔼[(Y − μ)²]. Combining Cauchy–Schwarz on (Y − μ)₊ with exact semivariance bounds yields a sharp lower envelope _+^3(Y)≥ (2)/(d)(max0, v-(μ d)/(2), (v-√(v(v-d^2)))/(2))^2 (the active support point t_(R) = 2ℒ_(SV)/d lies in [0, 1 − μ] automatically), certified for v > d² by explicit piecewise-quadratic dual tangent polynomials (Theorem 1). On the upper side, _+^3(Y)((1-μ)^2 d)/(2), (1-μ)/(2)(v+√(v(v-d^2))); the first term is attained exactly when v≥((1-μ)^2 d)/(2(1-μ)-d), and below this threshold the sharp value is the one-variable maximum of Theorem 2. Finally, at (μ, d, σ²) = (1/2, 1/4, 1/12), every mode-1/2 unimodal law has κ₊³ = 1/64, whereas the MMV extremizers attain sup = 1/32 (2× unimodal) and inf = 1/288 (2/9× unimodal, a 9× MMV range; Theorem 3). Exact rational checks at the tabulated cases, dual certificates (on a 201-point grid), and post-release review counterexamples are included in the companion verifier; the general proofs are analytic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bounded-support-mean-mad-variance-upside.pdf |  | `a222fa62c9221598fa77212fbfa24e607443dc0e9dee8cf9ff7e6630e3c3b1fe` | [Zenodo](https://zenodo.org/records/25672991/files/Jung_2026_bounded-support-mean-mad-variance-upside.pdf?download=1) |
| bounded-support-mean-mad-variance-upside-reproduction-1.0.4.zip |  | `add164488ba468c84885febf8e493b6cf6e2d926e9bdfdccc3d71376e0d372e1` | [Zenodo](https://zenodo.org/records/25672991/files/bounded-support-mean-mad-variance-upside-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_upside_cubic_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_upside_cubic_envelopes.py` (-ISB, -ISBO): `SUMMARY=8/8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25672991](https://doi.org/10.5281/zenodo.25672991) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648107](https://doi.org/10.5281/zenodo.25648107) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25543535](https://doi.org/10.5281/zenodo.25543535) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509767](https://doi.org/10.5281/zenodo.25509767) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397774](https://doi.org/10.5281/zenodo.25397774) |

## Cite

```bibtex
@misc{jung25397773,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Upside-Cubic Envelopes: Exact Quadratic Certificates, Support Clipping, and the 2× / 9/2× Unimodal Separation},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25672991}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
