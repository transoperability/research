# Bounded-Support Mean–MAD–Variance Semivariance Envelopes: Exact Quadratic Asymmetry Certificates, Support Clipping, and the 3/2 Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25397722](https://doi.org/10.5281/zenodo.25397722) · [All versions: 10.5281/zenodo.25397721](https://doi.org/10.5281/zenodo.25397721) · [Zenodo record](https://zenodo.org/records/25397722)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance semivariance envelopes, exact quadratic asymmetry certificates, support clipping

## Abstract

We establish exact closed-form upper and lower envelopes for the upward semivariance σ₊² = 𝔼[(Y − μ)₊²] (equivalently, the semivariance asymmetry σ₊² − σ₋² = 2σ₊² − v) over all distributions supported on [0, 1] with prescribed mean μ ∈ (0, 1/2], mean absolute deviation d = 𝔼[|Y − μ|], and variance v = σ² = 𝔼[(Y − μ)²]. We prove that the exact envelope combines a universal square-root-free quadratic asymmetry law (σ₊² − σ₋²)² ≤ v(v − d²)—certified by a 2-point dual tangent polynomial—with bounded-support linear clipping v-(μ d)/(2)≤σ_+^2≤((1-μ)d)/(2) (Theorem 1). When Y is unimodal with mode μ, Khintchine’s representation tightens the asymmetry law to (σ_+^2-σ_-^2)^2≤ v(v-(4)/(3)d^2) (Theorem 2), forcing σ₊² = σ₋² = 1/24 at (μ, d, v) = (1/2, 1/4, 1/12), whereas the 2-point MMV extremizer on {1/3, 1} with weights (3/4, 1/4) attains σ₊² = 1/16 (σ₋² = 1/48), yielding an exact 3/2 separation in upward semivariance and 3× separation in σ₊²/σ₋². All certificates and extremal laws are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bounded-support-mean-mad-variance-semivariance.pdf |  | `89fd526118d34e6f83f2628e4367a982539ccf0a5eb3f8af9918bf1d3591a138` | [Zenodo](https://zenodo.org/records/25397722/files/Jung_2026_bounded-support-mean-mad-variance-semivariance.pdf?download=1) |
| bounded-support-mean-mad-variance-semivariance-reproduction-1.0.0.zip |  | `6092016fcea083d12c9e0fbf49d08fe40e948ac2fe593d674115452ca5027b81` | [Zenodo](https://zenodo.org/records/25397722/files/bounded-support-mean-mad-variance-semivariance-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_semivariance_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_semivariance_envelopes.py` (-ISB, -ISBO): `CASE3_CLIP_SUP_7_80 CASE4_UNIMODAL_SEP_3_2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397722](https://doi.org/10.5281/zenodo.25397722) |

## Cite

```bibtex
@misc{jung25397721,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Semivariance Envelopes: Exact Quadratic Asymmetry Certificates, Support Clipping, and the 3/2 Unimodal Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397722}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
