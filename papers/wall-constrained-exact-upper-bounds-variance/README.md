# Wall-Constrained Exact Upper Bounds for Variance-Constrained Even Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25547785](https://doi.org/10.5281/zenodo.25547785) · [All versions: 10.5281/zenodo.25521928](https://doi.org/10.5281/zenodo.25521928) · [Zenodo record](https://zenodo.org/records/25547785)

**Keywords:** moment problem, even central moments, mean absolute deviation, Bernoulli inequality, variance trapezoid, B2AGI, Transoperability, Theory of Transoperability, ToT, Bernoulli

## Abstract

Earlier work derived the universal Hermite quadratic upper bound H_(2k)(L, d, v) for even central moments μ_(2k)(Y) = 𝔼[Y^(2k)] (k ≥ 1) of a centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with prescribed mean absolute deviation d = 𝔼|Y| and variance v = 𝔼[Y²] in the feasible trapezoid 𝒯_(L). Writing S = min (L, R) and T = max (L, R) = 1 − S, H_(2k) is exact whenever v ≥ d − ST (equivalently c = (Td − v)/(T − d) ≤ S) and p_(same) ≥ 0 (equivalently v ≤ v_(hi):= T²d/(2T − d)), leaving open the wall-constrained complement v ≤ d − ST on asymmetric intervals (T > S). We resolve this wall-constrained regime completely in closed form for every integer k ≥ 1. Defining w:= S(d − 2v)/(2ST − d) ∈ [S, T) and p_(S) = d/(2S), q = 1 − p_(S), p_(T) = (d/2 − wq)/(T − w), p_(w) = q − p_(T), we prove the exact upper bound μ_(2k)(Y) ≤ W_(2k)(L, d, v):= p_(T)T^(2k) + p_(w)w^(2k) + p_(S)S^(2k), attained simultaneously for all k ≥ 1 by the three-point law ω_(S, d, v) on {−L, −w, R} (or its sign reflection when L < R). The proof pairs the Hermite quadratic majorant P_(w, T) on the long side [0, T] with a matched quadratic majorant Q on the short side [0, S], whose nonnegativity follows from strict convexity and Bernoulli’s inequality. At the seam v = d − ST, W_(2k) joins H_(2k) continuously (w = c = S), strictly tightening H_(2k) for all v < d − ST and k ≥ 2; at v = v_(min)(L, d), it collapses to the two-point boundary law ν_(S, d). For completeness, we also record and prove the high-variance exact upper bound W_(2k)^(′) covering (v_(hi), d/2] where p_(same) < 0. All results are certified by a pure exact-rational verifier using only fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_wall-constrained-exact-upper-bounds-variance.pdf |  | `078c155275a7fb6675467c5dd4f7cbdcf585d05fd7fdd1670d7f7605813c4182` | [Zenodo](https://zenodo.org/records/25547785/files/Jung_2026_wall-constrained-exact-upper-bounds-variance.pdf?download=1) |
| wall-constrained-exact-upper-bounds-variance-reproduction-1.0.1.zip |  | `faeccb98582daf754610c37a20c00761f773e26b19c25f67f363e0efa242ddc0` | [Zenodo](https://zenodo.org/records/25547785/files/wall-constrained-exact-upper-bounds-variance-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_wall_even_max.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_wall_even_max.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547785](https://doi.org/10.5281/zenodo.25547785) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25521929](https://doi.org/10.5281/zenodo.25521929) |

## Cite

```bibtex
@misc{jung25521928,
  author = {Jung, Henry Chan},
  title = {Wall-Constrained Exact Upper Bounds for Variance-Constrained Even Central Moments},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547785}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
