# Skewness-Constrained Universal Simultaneous Minimizer and Exact Cone Threshold Under Fixed Support, Mean Absolute Deviation, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25460685](https://doi.org/10.5281/zenodo.25460685) · [All versions: 10.5281/zenodo.25460684](https://doi.org/10.5281/zenodo.25460684) · [Zenodo record](https://zenodo.org/records/25460685)

**Keywords:** moment problem, third moment, skewness, mean absolute deviation, variance, convex-derivative cone, sharp lower bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fix support bounds s, M > 0, mean absolute deviation d = 𝔼[|Y|], variance v = 𝔼[Y²], and third central moment γ = 𝔼[Y³] for a centered real random variable Y ∈ [−s, M]. We resolve the open question of whether a universal simultaneous minimizer persists across the convex-derivative cone 𝒢_(inc):= {g ∈ C²([0, max (s, M)]): g^(″) strictly increasing} once γ is fixed. The answer is a sharp cone threshold. On the interior three-point domain where a = (v)/(d) - (γ)/(2v) ∈ (0,s], b = (v)/(d) + (γ)/(2v) ∈ (0,M], and 4d²v³ ≤ 4v⁴ − d²γ², the unique three-point law Y_*^γ = (d)/(2a)δ_-a + (1 - (d)/(2a) - (d)/(2b))δ_0 + (d)/(2b)δ_b simultaneously and uniquely minimizes 𝔼[g(|Y|)] for every g in the strictly smaller cone 𝒢_(conv2):= {g ∈ C³([0, max (s, M)]): g^(″) strictly increasing and g^(‴) nondecreasing on (0, max (s, M))}. In particular, this yields exact closed-form sharp lower bounds for all absolute moments 𝔼[|Y|^(p)] (p ≥ 3), including 𝔼[|Y|³] ≥ v²/d + dγ²/(4v²) and kurtosis 𝔼[Y⁴]/v² ≥ v/d² + 3γ²/(4v³). Conversely, universality strictly fails inside 𝒢_(inc) 𝒢_(conv2): at (d, v, γ) = (9/25, 81/200,567/800) and g(u) = u^3 - (1)/(10)u^4 ∈ G_inc, an explicit four-point competitor achieves 𝔼[g(|Y_(alt)|)] − 𝔼[g(|Y_(*)^(γ)|)] = −113/28000 < 0 while remaining strictly above Y_(*)^(γ) for every p ∈ {3, 4, 5, 6}. All identities, certificates, and witnesses are verified in exact rational arithmetic using pure fractions.Fraction (12/12 checks, 40 laws, 160 dual certificates, 5,440 evaluations).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| skewness-constrained-universal-simultaneous-minimizer-exact-reproduction-1.0.0.zip | 167,168 | `4e7375bb983c6ceeeedb03f1082a07f4dfe50be17637dcecb33409fbefaa9c5e` | [Zenodo](https://zenodo.org/records/25460685/files/skewness-constrained-universal-simultaneous-minimizer-exact-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_skewness-constrained-universal-simultaneous-minimizer-exact.pdf](Jung_2026_skewness-constrained-universal-simultaneous-minimizer-exact.pdf) | 134,638 | `fa7fa5439e0cbde4e94bd534597635eeeb3a7c65bae2189161924ed1dbd15a83` | [Zenodo](https://zenodo.org/records/25460685/files/Jung_2026_skewness-constrained-universal-simultaneous-minimizer-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_skew_cone_minimizer.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_skew_cone_minimizer.py` (-ISB, -ISBO): `LAWS=40,CERTS=160,EVALS=5440`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460685](https://doi.org/10.5281/zenodo.25460685) |

## Cite

```bibtex
@misc{jung25460684,
  author = {Jung, Henry Chan},
  title = {Skewness-Constrained Universal Simultaneous Minimizer and Exact Cone Threshold Under Fixed Support, Mean Absolute Deviation, and Variance},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25460685}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
