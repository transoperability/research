# A Universal Hermite Upper Bound and Simultaneous Exact Attainment for Variance-Constrained Even Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25547568](https://doi.org/10.5281/zenodo.25547568) · [All versions: 10.5281/zenodo.25516779](https://doi.org/10.5281/zenodo.25516779) · [Zenodo record](https://zenodo.org/records/25547568)

**Keywords:** moment problem, even central moments, mean absolute deviation, Hermite interpolation, variance trapezoid, B2AGI, Transoperability, Theory of Transoperability, ToT, Hermite

## Abstract

Earlier work resolved the exact lower bound M_(2k)^(min)(L, d, v) for all even central moments μ_(2k)(Y) = 𝔼[Y^(2k)] (k ≥ 1) of a centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with prescribed mean absolute deviation d = 𝔼|Y| and variance v = 𝔼[Y²] in the feasible trapezoid 𝒯_(L), leaving open the corresponding upper bound for k ≥ 2. We prove a universal closed-form upper bound valid for every integer k ≥ 1 and every (d, v) ∈ 𝒯_(L) with d < T:= max (L, R): setting c:= (Td − v)/(T − d), we have μ_2k(Y)≤ H_2k(L,d,v):=(d-c)/(T-c)T^2k+(T-d)/(T-c)c^2k, derived in one step from the Hermite quadratic interpolation remainder for t ↦ t^(2k) on [0, T] at nodes {c, T}. Crucially, H_(2k)(L, d, v) is exact—attained simultaneously for all k ≥ 1—in two broad regimes: (i) on the entire symmetric trapezoid 𝒯_(1/2) (L=R=(1)/(2)) via an explicit symmetric four-point law on -(1)/(2),-c,c,(1)/(2), and (ii) on every asymmetric point satisfying c ≤ S:= min (L, R) and p_same:=1-(d-c)/(T-c)-(d)/(2c)≥ 0 via the three-point law on {−L, −c, c} (or its sign reflection when L < R). Combined with M_(2k)^(min)(L, d, v), this yields the complete exact feasible band for all even central moments across the symmetric trapezoid and, on each asymmetric trapezoid, exactly on the region max {v_(min)(L, d), d − LR} ≤ v ≤ T²d/(2T − d), extended to T²d/(2T − d) < v ≤ d/2 by the companion sharp bound H_(2k)^(*). All identities, residuals, and witnesses are certified by a pure exact-rational verifier using only fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-hermite-upper-bound-simultaneous-exact-reproduction-1.0.1.zip |  | `34a6fbeea1a6dc4833aa74e886a9258be38ba2b9def3f93191fc1c6718a7932c` | [Zenodo](https://zenodo.org/records/25547568/files/universal-hermite-upper-bound-simultaneous-exact-reproduction-1.0.1.zip?download=1) |
| Jung_2026_universal-hermite-upper-bound-simultaneous-exact.pdf |  | `6b53f0f66f5032877f42271ac9becfb93e4b38429386f86640da9a4db3951327` | [Zenodo](https://zenodo.org/records/25547568/files/Jung_2026_universal-hermite-upper-bound-simultaneous-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_hermite_even_max.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hermite_even_max.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547568](https://doi.org/10.5281/zenodo.25547568) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25516780](https://doi.org/10.5281/zenodo.25516780) |

## Cite

```bibtex
@misc{jung25516779,
  author = {Jung, Henry Chan},
  title = {A Universal Hermite Upper Bound and Simultaneous Exact Attainment for Variance-Constrained Even Central Moments},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547568}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
