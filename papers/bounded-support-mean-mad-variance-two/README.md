# Bounded-Support Mean–MAD–Variance Two-Sided Chebyshev Envelopes: Exact Quadratic Certificates, Reverse-Cantelli Lower Bounds, and the 9/4 Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25397705](https://doi.org/10.5281/zenodo.25397705) · [All versions: 10.5281/zenodo.25397704](https://doi.org/10.5281/zenodo.25397704) · [Zenodo record](https://zenodo.org/records/25397705)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, bounded-support mean–mad–variance two-sided chebyshev envelopes, exact quadratic certificates, reverse-cantelli lower bounds

## Abstract

We establish exact closed-form rational upper and lower envelopes for the two-sided deviation probability ℙ(|Y − μ| ≥ δ) over all distributions supported on [0, 1] with prescribed mean μ ∈ (0, 1/2], mean absolute deviation d = 𝔼[|Y − μ|], and variance σ² = 𝔼[(Y − μ)²]. Unlike classical Chebyshev (σ²/δ²), Markov (d/δ), or symmetric Cantelli bounds, the bounded asymmetric support [−μ, 1 − μ] splits the dual quadratic certificate into two branches sharing a common curvature c₃ but independent slopes a₊, a₋. For the upper envelope (Theorem 1), seven explicit rational certificates—including two asymmetric chordal bounds for δ ≤ μ and a half-range pair for δ ∈ (μ, 1 − μ]—govern the exact supremum. For the lower envelope (Theorem 2), convexity (c₃ > 0) dominates at high variance while a concave reverse-Cantelli certificate (c₃ < 0) dominates when d > δ. Finally, we prove an exact 9/4 unimodal separation (Theorem 3): at (μ, d, σ², δ) = (1/2, 1/4, 1/12, 1/3), the MMV supremum attains 3/4 whereas every symmetric-unimodal (and Gauss mode-μ) law with the same (μ, d, σ²) satisfies ℙ(|Y − μ| ≥ δ) ≤ 1/3. All certificates and extremal laws are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-two-reproduction-1.0.0.zip |  | `1d670498a521f954811d1dbed556163bce11f43e6b995a5c73616e00c9da1eaa` | [Zenodo](https://zenodo.org/records/25397705/files/bounded-support-mean-mad-variance-two-reproduction-1.0.0.zip?download=1) |
| Jung_2026_bounded-support-mean-mad-variance-two.pdf |  | `a4b288fee3711365696553007aba88d4d0f54774059f87d25dfec2b8706681c8` | [Zenodo](https://zenodo.org/records/25397705/files/Jung_2026_bounded-support-mean-mad-variance-two.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper.tex`, `verify_mmv_chebyshev_envelopes.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_chebyshev_envelopes.py` (-ISB, -ISBO): `CASE4_INF_3_7 CASE5_REV_CANTELLI_3_7 CASE6_UNIMODAL_SEP_9_4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397705](https://doi.org/10.5281/zenodo.25397705) |

## Cite

```bibtex
@misc{jung25397704,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Two-Sided Chebyshev Envelopes: Exact Quadratic Certificates, Reverse-Cantelli Lower Bounds, and the 9/4 Unimodal Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397705}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
