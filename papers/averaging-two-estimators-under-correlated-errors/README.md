# Averaging Two Estimators Under Correlated Errors: Cross-Moment Bounds and Additive Error-Chain Growth

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25773373](https://doi.org/10.5281/zenodo.25773373) · [All versions: 10.5281/zenodo.25522269](https://doi.org/10.5281/zenodo.25522269) · [Zenodo record](https://zenodo.org/records/25773373)

**Keywords:** convex combination, correlated estimators, mean squared error, Hilbert space, cross-moments, additive error chains, forecast combination puzzle, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine when a convex combination of two square-integrable vector-valued estimators (allowing both nonzero bias and arbitrary cross-moment correlation) achieves strictly smaller mean squared error than either component alone, and, under an additive error model, we characterize the exact second-moment growth of finite additive error chains. Building on the two-forecast variance formula of Bates and Granger (1969), we prove in any real Hilbert space ℋ that for errors U, V with a = 𝔼∥U∥², b = 𝔼∥V∥², cross-moment c = 𝔼⟨U, V⟩ (which equals covariance only in the zero-mean case), and D = a + b − 2c = 𝔼∥U − V∥² > 0, the unique convex minimizer (weight on V) is λ^(*) = clip ((a − c)/D, 0, 1), yielding strict improvement over min (a, b) if and only if c < min (a, b), with interior risk R^(*) = (ab − c²)/D. We derive the exact penalty of substituting the uncorrelated weight λ_(ind) = a/(a + b) (weight on V): in the interior regime it equals c²(b − a)²/((a + b)²D) (which vanishes whenever a = b), and in the boundary regime at (a, b, c) = (1, 4, 2) (where c ≥ min (a, b)) it raises risk from 1 to 36/25; in either regime the uncorrelated-weight average is strictly worse than the better single estimator if and only if c > m(a + b)/(2M), where m = min (a, b) and M = max (a, b) > 0. For additive error chains E_t=∑_i=1^tε_i with equal step second moments v, the linear law 𝔼∥E_(t)∥² = tv holds whenever all pairwise cross-moments vanish; in general it holds exactly when their sum is zero. Without that assumption, 𝔼∥E_(t)∥² lies in [0, t²v], and for t ≥ 2 every value in this interval is attained when dim ℋ ≥ 2 (e.g., 0 and 4 at t = 2, 1 and 9 at t = 3 for unit-variance Rademacher increments). Every analytic theorem is proved in full; an accompanying standard-library exact rational script verifies the quadratic, gap, penalty, and harm-threshold identities across 625 two-point error pairs (12,600 grid comparisons, 600 general penalty checks, 392 interior closed-form penalty checks, 208 boundary closed-form penalty checks, and 600 harm-threshold checks), the shared-noise counterexample, and the t = 2, 3, 4, 5 Rademacher chain extremes; the script also checks the simple-average comparison (Remark: 600 harm-threshold, 600 threshold-gap, 392 interior-penalty, and 288 penalty-ratio checks); a deterministic operator-norm perturbation threshold ∥Σ̂ − Σ∥_(op) < γ/2 and a conservative bounded-error matrix Bernstein sample-size threshold for k ≥ 3 estimators (Section 6) are proved analytically, together with the sharpness construction and monotonicity remark, and are not covered by the script.

Open question. Open: For k ≥ 3 estimators, what is the largest constant κ such that ∥Σ̂ − Σ∥_(op) < κγ guarantees dominance over all Σ and symmetric perturbations (item 2 gives κ ≥ 1/2), what is the corresponding explicit threshold on n under a sub-Gaussian tail assumption on e, and what is the optimal order (and sharpest constant) of n in γ, B, and Σ under bounded errors? Start here: The smallest nontrivial open case is k = 3 correlated scalar estimators with a rank-2 or nearly singular covariance matrix Σ estimated from n ∈ {10, 20, 50} samples. A researcher can extend the exact rational penalty check in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| averaging-two-estimators-under-correlated-errors-reproduction-1.0.7.zip |  | `9f78521e459ad9657d8308a50c69dd95c5fc29bbb1403b757ca3b5b6ae76fef7` | [Zenodo](https://zenodo.org/records/25773373/files/averaging-two-estimators-under-correlated-errors-reproduction-1.0.7.zip?download=1) |
| Jung_2026_averaging-two-estimators-under-correlated-errors.pdf |  | `73a57f40ebbb9c7395fbab79425c8d3f24f9f3d42233d8563a38aa3db3dd9fcc` | [Zenodo](https://zenodo.org/records/25773373/files/Jung_2026_averaging-two-estimators-under-correlated-errors.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_cross_moment.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cross_moment.py` (-ISB, -ISBO): `chains: t2_same=4 t2_orth=2 t2_opp=0 t3_same=9 t3_alt=1 t4_same=16 t4_bal=0 t5_same=25 t5_bal=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25773373](https://doi.org/10.5281/zenodo.25773373) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25732990](https://doi.org/10.5281/zenodo.25732990) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25693668](https://doi.org/10.5281/zenodo.25693668) |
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
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25773373}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
