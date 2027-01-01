# Unbounded sign-representation density gaps beyond the Fourier support: monotone families and a computer-free proof for (n ≥ 16)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25682541](https://doi.org/10.5281/zenodo.25682541) · [All versions: 10.5281/zenodo.25575526](https://doi.org/10.5281/zenodo.25575526) · [Zenodo record](https://zenodo.org/records/25682541)

**Keywords:** Boolean functions, sign representation, polynomial threshold functions, Fourier support, monotone functions, density gap, block splitting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let f: {−1, 1}^(n) → {−1, 1} be a Boolean function, let d^(strict)(f) denote the minimum number of nonzero monomials in a multilinear polynomial that strictly sign-represents f, and let d_(in)^(strict)(f) denote the minimum density when monomials are restricted to the Fourier support W_(f). Building on Öztop’s seven-variable monotone example (d^(strict)(f) = 9, d_(in)^(strict)(f) = 10) answering Saks’s Questions 2.21–2.22 under the strict sign convention, we study how large the gaps d_(in)^(strict)(f) − d^(strict)(f) and d_(in)^(ns)(f) − d^(ns)(f) can grow. Öztop also stated the same unit gap under Saks’s non-strict convention (≥ 0 for +1, < 0 for −1) for all n ≥ 7, with a computer-assisted proof deferred to an unposted companion report. We establish three results. First, an elementary oscillation-dominance block-splitting lemma gives a lower bound on d_(in) across independent variable blocks under both the strict and non-strict conventions, using the exact Fourier decomposition of the weight-1 antichain gate and explicit threshold constants to convert strict order separation into strict sign representations on disjoint supports. Second, applying this lemma to a monotone weight-1 antichain gate family M_(k, s) on n = 8k + s variables yields d^(strict)(M_(k, s)) ≤ 17k − 7 + s and d_(in)^(strict)(M_(k, s)) ≥ d_(in)^(ns)(M_(k, s)) ≥ 18k − 8 + s, giving gap at least k − 1 under both conventions (asymptotic ratio of bounds 18/17). At k = 2 (n = 16, …, 23), combined with k ≥ 3, this gives d_(in)^(ns)(M_(k, s)) ≥ 28 + s > 27 + s ≥ d^(strict)(M_(k, s)) ≥ d^(ns)(M_(k, s)) for every n ≥ 16, supplying, for every n ≥ 16, a monotone function with a non-strict gap, proved without computer search from Öztop’s analytic strict values alone; this does not prove the non-strict gap for Öztop’s own functions G_(m), nor for 7 ≤ n ≤ 15. Third, iterating the three-block monotone gate M₃ produces superlinear gaps of at least (5^(r) + 3)/4 = Ω(n^(log₃5)) under the strict convention for every r ≥ 0 and under the non-strict convention for every r ≥ 1 (at r = 0 the non-strict gap is the unresolved base case), while iterating the one-sided decision-list selector L₂ yields superlinear gaps of at least (3^(r) + 1)/2 = Ω(n^(log₂3)) under the strict convention for every r ≥ 0 and under the non-strict convention for every r ≥ 1. Exact integer-arithmetic verifiers accompany the paper, checking the finite instances, upper-bound margins, Fourier structure at M₂ and L₂, and closed-form arithmetic assuming the lower-bound recurrences.

Open question. (1) Does the pure-z part C(z) in a Fourier-supported representation of M_(k, s) necessarily require k terms (strict) or k − 1 terms (non-strict), which would improve the ratio bound from 18/17 to 19/17, or is 18k − 8 + s sharp? Note that the block-averaged conditions (C(z) > 0 for w(z) ≥ 2, C(z) < 0 for w(z) = 0) alone do not suffice (for k = 2, C(z) = z₁ satisfies them). (2) Can the non-strict gap for 7 ≤ n ≤ 15 also be proved without computer search? (3) Can the ratio d_(in)(f)/d(f) grow … Start here. Run verification/verify_repaired_bounds_v101.py for the repaired v1.0.1 closed-form checks, and reproduce TOTAL_FNV1A_64=5a6ae261c10ba173 with the preserved v1.0.0 verifiers in verification/.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unbounded-sign-representation-density-gaps-beyond-reproduction-1.0.6.zip |  | `1165b7ef5db97bcdac1ee4948fbf0a0426b018844721f19497a897996d6facb4` | [Zenodo](https://zenodo.org/records/25682541/files/unbounded-sign-representation-density-gaps-beyond-reproduction-1.0.6.zip?download=1) |
| Jung_2026_unbounded-sign-representation-density-gaps-beyond.pdf |  | `5836358ce2b64a2c4523310e6c71279c8164857e4fdc6c6931bf4bc68e4b5404` | [Zenodo](https://zenodo.org/records/25682541/files/Jung_2026_unbounded-sign-representation-density-gaps-beyond.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SignDensityGap.lean`: `'OztopUnboundedGap.thm12_saks_nonstrict_n16_analytic_gap' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_sign_density_gap.c` (-O0, -O3): `ALL_6_SUITES_PASS`
- `check_independent_sign_density.py` (-ISB, -ISBO): `ALL SELECTED CHECKS PASS (A,B,C,D,E,F,G)`
- `verify_repaired_bounds_v101.py` (-ISB, -ISBO): `REPAIRED_V101_ALL_PASS`
- `verify_sign_density_gap.py` (-ISB, -ISBO): `ALL_6_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25682541](https://doi.org/10.5281/zenodo.25682541) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25667324](https://doi.org/10.5281/zenodo.25667324) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25639087](https://doi.org/10.5281/zenodo.25639087) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25627049](https://doi.org/10.5281/zenodo.25627049) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617815](https://doi.org/10.5281/zenodo.25617815) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609309](https://doi.org/10.5281/zenodo.25609309) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25575527](https://doi.org/10.5281/zenodo.25575527) |

## Cite

```bibtex
@misc{jung25575526,
  author = {Jung, Henry Chan},
  title = {Unbounded sign-representation density gaps beyond the Fourier support: monotone families and a computer-free proof for (n ≥ 16)},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25682541}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
