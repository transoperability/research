# Mean–MAD–Variance Tail Probability Envelopes on the Line, Bounded-Support Attainment, and the Factor-of-Two Unimodality Sharpening

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25645409](https://doi.org/10.5281/zenodo.25645409) · [All versions: 10.5281/zenodo.25639364](https://doi.org/10.5281/zenodo.25639364) · [Zenodo record](https://zenodo.org/records/25645409)

**Keywords:** mean-MAD-variance, tail probability, unimodality, Khinchine representation, Cantelli inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, mean--MAD--variance

## Abstract

How large can ℙ(Y ≥ μ + Δ) be when the mean μ, the mean absolute deviation d and the variance σ² of Y are all known? We give the answer for every Δ > 0 on the real line. For Δ > d it is (σ^2-d^2)/(σ^2+Δ^2-2dΔ) while the variance is below (dΔ^2)/(2Δ-d), and the MAD–Markov bound (d)/(2Δ) from there on; the latter is the large-threshold value in the bounded-support mean–MAD problem of Roos, Brekelmans, van Eekelen, den Hertog and van Leeuwaarden. For Δ ≤ d it is min12(1+√(1-d^2/σ^2)),(d)/(2Δ). The first formula is Cantelli’s inequality applied to |Y − μ|. On [0, 1] the same values remain upper bounds; we give sufficient conditions for attainment there, and do not determine the bounded-support value when they fail. For a unimodal law on [0, 1] with mode at most μ, Khinchine’s representation gives, at x = μ + Δ, the bound (d)/(4Δ) for μ<x≤(1+μ)/(2) (that is, Δ≤(1-μ)/(2)), half the MAD bound, and (1-x)/((1-μ)^2)d above that point. An exact rational example attains both bounds at the same mean, MAD and variance, with ratio two.

Open question. Theorem (in the paper) settles mean, MAD and variance without a shape condition. What is the largest ℙ(Y ≥ x) over unimodal laws when all three are fixed? Theorem (in the paper) gives the value only when the variance can be reached with every point of Z above μ at z^(⋆). A first step is μ=12, m_0=12, x=710: find the range of σ² in which (d)/(4Δ) is attained, and the value just outside it.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_bounded-support-mean-mad-variance-tail.pdf](Jung_2026_bounded-support-mean-mad-variance-tail.pdf) | 132,894 | `ed9e1c37d0367bac2551962b87f65acd281556e1141cba15a7075734c03dcd58` | [Zenodo](https://zenodo.org/records/25645409/files/Jung_2026_bounded-support-mean-mad-variance-tail.pdf?download=1) |
| bounded-support-mean-mad-variance-tail-reproduction-1.0.6.zip | 165,797 | `4ffc3d04d02a0ddd37967a0a184eb637d0bb800e7f6ab6fed61b35196159ce2c` | [Zenodo](https://zenodo.org/records/25645409/files/bounded-support-mean-mad-variance-tail-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-26 | [10.5281/zenodo.25645409](https://doi.org/10.5281/zenodo.25645409) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25643833](https://doi.org/10.5281/zenodo.25643833) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25642005](https://doi.org/10.5281/zenodo.25642005) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25639365](https://doi.org/10.5281/zenodo.25639365) |

## Cite

```bibtex
@misc{jung25639364,
  author = {Jung, Henry Chan},
  title = {Mean–MAD–Variance Tail Probability Envelopes on the Line, Bounded-Support Attainment, and the Factor-of-Two Unimodality Sharpening},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25645409}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
