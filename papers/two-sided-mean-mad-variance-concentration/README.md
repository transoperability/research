# Two-Sided Mean–MAD–Variance Concentration Envelopes and Unimodal Sharpening

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25865415](https://doi.org/10.5281/zenodo.25865415) · [All versions: 10.5281/zenodo.25865414](https://doi.org/10.5281/zenodo.25865414) · [Zenodo record](https://zenodo.org/records/25865415)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Mean--MAD--Variance, Concentration inequality, Gauss--Winckler, Khinchine representation

## Abstract

We establish exact two-sided concentration envelopes ℙ(|Y − μ| ≥ Δ) for bounded-support random variables Y ∈ [0, 1] with fixed mean μ, mean absolute deviation d = 𝔼|Y − μ|, and variance σ². First, in the general non-unimodal class 𝒫([0, 1]; μ, d, σ²), applying Cantelli’s one-sided inequality to the nonnegative deviation Z = |Y − μ| yields the closed-form coupled MMV concentration bound (σ^2 - d^2)/(σ^2 + Δ^2 - 2dΔ) for d² ≤ σ² < dΔ, which strictly sharpens both Chebyshev’s (σ^2)/(Δ^2) and MAD–Markov’s (d)/(Δ), and is attained by a symmetric four-point law whenever Δ ≤ min (μ, 1 − μ). Second, in the symmetric-mode unimodal class 𝒰([0, 1]; m₀ = μ, μ, d, σ²), Khinchine’s representation |Y-μ| d= U W implies the strengthened unimodal variance floor σ^2 ≥ (4)/(3)d^2 and gives the dual bound min ((d)/(2Δ), (4σ^2)/(9Δ^2)) for Δ ≤ min (μ, 1 − μ), which combines the classical Winckler (r = 1) and Gauss inequalities. It is attained exactly when σ^2=(4)/(3)dΔ or σ² = dΔ (with room in [0, 1]), and is strict for all other σ². All bounds and regime boundaries are certified by exact rational witnesses and negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-sided-mean-mad-variance-concentration.pdf](Jung_2026_two-sided-mean-mad-variance-concentration.pdf) | 117,637 | `4c275aa45b2ca4ccdda12090861fd9e4b15b685a9e3dee9ea53d7c96a06898d3` | [Zenodo](https://zenodo.org/records/25865415/files/Jung_2026_two-sided-mean-mad-variance-concentration.pdf?download=1) |
| two-sided-mean-mad-variance-concentration-reproduction-1.0.0.zip | 140,157 | `1b20758a1968838cca98c7982f1f04906e71d4fe4177a15d419ff6f42bdd5553` | [Zenodo](https://zenodo.org/records/25865415/files/two-sided-mean-mad-variance-concentration-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25865415](https://doi.org/10.5281/zenodo.25865415) |

## Cite

```bibtex
@misc{jung25865414,
  author = {Jung, Henry Chan},
  title = {Two-Sided Mean–MAD–Variance Concentration Envelopes and Unimodal Sharpening},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865415}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
