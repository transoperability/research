# Global-in-γ Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25872190](https://doi.org/10.5281/zenodo.25872190) · [All versions: 10.5281/zenodo.25466355](https://doi.org/10.5281/zenodo.25466355) · [Zenodo record](https://zenodo.org/records/25872190)

**Keywords:** kurtosis, skewness, mean absolute deviation, compact support, intermediate value theorem, global root separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On [−M, M] (M > 0), minimizing kurtosis 𝔼[X⁴] for zero-mean laws with prescribed mean absolute deviation d ∈ (0, M), variance v ∈ (d², Md), and third moment γ = 𝔼[X³] reduces to inverting a cubic R(a; d, v, γ, M) = 0 for the lower support parameter a of a pinned three-atom measure. Along any wall fiber through (a_(max), b_(min)(a_(max), M), θ) ∈ ℬ_(M)^(max) (0 < a_(max) < M/2, 0 < θ < 1), where a_(max) is a double root at γ = γ_(max)(d, v; M), we prove global-in-γ real-rootedness, strict root interlacing a₁(γ) < a₁(γ_(max)) < −M < 0 < a_(*) < a₂(γ) < a_(max) < a₃(γ), and branch monotonicity for every γ < γ_(max) using only the Intermediate Value Theorem and Vieta’s formula—without cubic discriminants. The proof exploits the exact affine dependence of R on γ and the unique γ-independent pivot a_(*) = Md/(2M − d), at which R(a_(*)) is strictly negative for all γ ∈ ℝ. Above the wall (γ > γ_(max)), every real root lies strictly in (a₁(γ_(max)), a_(*)), and a rational counterexample shows that Δ_(R) > 0 can recur above γ_(max). Representative identities, sign brackets, the counterexample, and a negative control are checked in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_global-root-separation-exact-pivot-invariance.pdf](Jung_2026_global-root-separation-exact-pivot-invariance.pdf) | 142,033 | `b1c73ecced0552b1d4dc8a3e490d00a441ba3873d5a02e4e7e8a0db34576e4e8` | [Zenodo](https://zenodo.org/records/25872190/files/Jung_2026_global-root-separation-exact-pivot-invariance.pdf?download=1) |
| global-root-separation-exact-pivot-invariance-reproduction-1.0.3.zip | 170,680 | `9f6ae8970ab87376c6edb18b942c29d5e4c96b349cd0ffeeefef0788e01bc09c` | [Zenodo](https://zenodo.org/records/25872190/files/global-root-separation-exact-pivot-invariance-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_global_ivt.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_global_ivt.py` (-ISB, -ISBO): `SUMMARY=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25872190](https://doi.org/10.5281/zenodo.25872190) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25857923](https://doi.org/10.5281/zenodo.25857923) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25856015](https://doi.org/10.5281/zenodo.25856015) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466356](https://doi.org/10.5281/zenodo.25466356) |

## Cite

```bibtex
@misc{jung25466355,
  author = {Jung, Henry Chan},
  title = {Global-in-γ Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25872190}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
