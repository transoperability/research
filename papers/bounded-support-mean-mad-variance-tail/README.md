# Mean–MAD–Variance Tail Probability Envelopes on the Line, Bounded-Support Attainment, and the Factor-of-Two Unimodality Sharpening

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25667193](https://doi.org/10.5281/zenodo.25667193) · [All versions: 10.5281/zenodo.25639364](https://doi.org/10.5281/zenodo.25639364) · [Zenodo record](https://zenodo.org/records/25667193)

**Keywords:** mean-MAD-variance, tail probability, unimodality, Khinchine representation, Cantelli inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, mean--MAD--variance

## Abstract

How large can ℙ(Y ≥ μ + Δ) be when the mean μ, the mean absolute deviation d and the variance σ² of Y are all known? We give the answer for every Δ > 0 on the real line. For Δ > d it is (σ^2-d^2)/(σ^2+Δ^2-2dΔ) while the variance is below (dΔ^2)/(2Δ-d), and the MAD–Markov bound (d)/(2Δ) from there on; the latter is the large-threshold value in the bounded-support mean–MAD problem of Roos, Brekelmans, van Eekelen, den Hertog and van Leeuwaarden. For Δ ≤ d it is min12(1+√(1-d^2/σ^2)),(d)/(2Δ). The first formula is Cantelli’s inequality applied to |Y − μ|. On [0, 1] the same values remain upper bounds; we give sufficient conditions for attainment there, which are necessary and sufficient in the (d)/(2Δ) regime. For a unimodal law on [0, 1] with mode at most μ, Khinchine’s representation gives, at x = μ + Δ, the bound (d)/(4Δ) for μ<x≤(1+μ)/(2) (that is, Δ≤(1-μ)/(2)), half the MAD bound, and (1-x)/((1-μ)^2)d above that point. An exact rational example attains both bounds at the same mean, MAD and variance, with ratio two.

Open question. (1) At μ=m_0=12, x=710, what is the closed-form unimodal maximum of ℙ(Y ≥ x) when σ² lies outside [(4d)/(15(2-5d)),(3d)/(10)]? (2) Where are the necessity boundaries for the first and third cases of Corollary (in the paper)? (3) How does Theorem (in the paper)’s two-regime structure change when m₀ > μ? Start here. Verify the rational checkpoints with python3 -I -S -B -W error verification/verify_release.py –mode=self and extend the script at d=15, μ=m_0=12, x=710, testing σ^2=(1)/(16)>(3)/(50) and σ^2=(1)/(20)<(4)/(75).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_bounded-support-mean-mad-variance-tail.pdf |  | `59e170979dfcb6015ad952f13526c500f90ca70a646a822eee10c8608df6f08e` | [Zenodo](https://zenodo.org/records/25667193/files/Jung_2026_bounded-support-mean-mad-variance-tail.pdf?download=1) |
| bounded-support-mean-mad-variance-tail-reproduction-1.0.8.zip |  | `8fa5a857f454015ca8a4cb99e3b3a5346075cc6de7e67266abc737502b265204` | [Zenodo](https://zenodo.org/records/25667193/files/bounded-support-mean-mad-variance-tail-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25667193](https://doi.org/10.5281/zenodo.25667193) |
| 1.0.7 | 2026-12-26 | [10.5281/zenodo.25650868](https://doi.org/10.5281/zenodo.25650868) |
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
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25667193}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
