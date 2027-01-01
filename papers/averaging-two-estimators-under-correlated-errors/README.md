# Averaging Two Estimators Under Correlated Errors: Cross-Moment Bounds and Additive Error-Chain Growth

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25639443](https://doi.org/10.5281/zenodo.25639443) · [All versions: 10.5281/zenodo.25522269](https://doi.org/10.5281/zenodo.25522269) · [Zenodo record](https://zenodo.org/records/25639443)

**Keywords:** convex combination, correlated estimators, mean squared error, Hilbert space, cross-moments, additive error chains, forecast combination puzzle, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine when a convex combination of two square-integrable vector-valued estimators (allowing both nonzero bias and arbitrary cross-moment correlation) achieves strictly smaller mean squared error than either component alone, and, under an additive error model, we characterize the exact second-moment growth of finite additive error chains. Building on the two-forecast variance formula of Bates and Granger (1969), we prove in any real Hilbert space ℋ that for errors U, V with a = 𝔼∥U∥², b = 𝔼∥V∥², cross-moment c = 𝔼⟨U, V⟩ (which equals covariance only in the zero-mean case), and D = a + b − 2c = 𝔼∥U − V∥² > 0, the unique convex minimizer (weight on V) is λ^(*) = clip ((a − c)/D, 0, 1), yielding strict improvement over min (a, b) if and only if c < min (a, b), with interior risk R^(*) = (ab − c²)/D. We derive the exact penalty of substituting the uncorrelated weight λ_(ind) = a/(a + b) (weight on V): in the interior regime it equals c²(b − a)²/((a + b)²D), and in the boundary regime at (a, b, c) = (1, 4, 2) (where c ≥ min (a, b)) it raises risk from 1 to 36/25. For additive error chains E_t=∑_i=1^tε_i with equal step second moments v, the linear law 𝔼∥E_(t)∥² = tv holds whenever all pairwise cross-moments vanish; in general it holds exactly when their sum is zero. Without that assumption, 𝔼∥E_(t)∥² lies in [0, t²v], and for t ≥ 2 every value in this interval is attained when dim ℋ ≥ 2 (e.g., 0 and 4 at t = 2, 1 and 9 at t = 3 for unit-variance Rademacher increments). Every analytic theorem is proved in full; an accompanying standard-library exact rational script verifies the quadratic, gap, and penalty identities across 625 two-point error pairs (12,600 grid comparisons, 600 general penalty checks, and 392 interior closed-form penalty checks), the shared-noise counterexample, and the t = 2, 3 chain extremes; the sharpness construction and monotonicity remark are proved analytically and are not covered by the script.

Open question. Open: When k ≥ 3 estimators have unknown error second-moment matrix Σ = 𝔼[ee^(⊤)] (the covariance matrix only in the zero-mean case) estimated by Σ̂ from n validation samples, with oracle weight λ^(*) = arg min_(λ ∈ Δ_(k − 1))λ^(⊤)Σλ and plug-in weight λ̂^(*) = arg min_(λ ∈ Δ_(k − 1))λ^(⊤)Σ̂λ, what exact threshold on ∥Σ̂ − Σ∥ (in operator norm, deterministically or with probability at least 1 − δ), in terms of the oracle gain γ = min {min_(i)Σ_(ii), k⁻²1^(⊤)Σ1} − (λ^(*))^(⊤)Σλ^(*) > 0, … Start here: The smallest nontrivial open case is k = 3 correlated scalar estimators with a rank-2 or nearly singular covariance matrix Σ estimated from n ∈ {10, 20, 50} samples. A researcher can extend the exact rational penalty check in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| averaging-two-estimators-under-correlated-errors-reproduction-1.0.4.zip | 116,392 | `f2f2f12d81e0c7e890572dbcd038253710ab7f5872c36d7b065f3d2b1b1e3057` | [Zenodo](https://zenodo.org/records/25639443/files/averaging-two-estimators-under-correlated-errors-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_averaging-two-estimators-under-correlated-errors.pdf](Jung_2026_averaging-two-estimators-under-correlated-errors.pdf) | 101,570 | `c3526ca07167288d23a4326cc28ca12c34e0057155b5608ace113778a6f6107e` | [Zenodo](https://zenodo.org/records/25639443/files/Jung_2026_averaging-two-estimators-under-correlated-errors.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_cross_moment.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cross_moment.py` (-ISB, -ISBO): `chains: t2_same=4 t2_orth=2 t2_opp=0 t3_same=9 t3_alt=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25639443](https://doi.org/10.5281/zenodo.25639443) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25633768](https://doi.org/10.5281/zenodo.25633768) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25616222](https://doi.org/10.5281/zenodo.25616222) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25546466](https://doi.org/10.5281/zenodo.25546466) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522270](https://doi.org/10.5281/zenodo.25522270) |

## Cite

```bibtex
@misc{jung25522269,
  author = {Jung, Henry Chan},
  title = {Averaging Two Estimators Under Correlated Errors: Cross-Moment Bounds and Additive Error-Chain Growth},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639443}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
