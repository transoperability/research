# Exact Fiber Polytopes, Interior Unique Recovery, and Central q-Nomial Collisions for q-ary Cyclic Moving Sums

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25615180](https://doi.org/10.5281/zenodo.25615180) · [All versions: 10.5281/zenodo.25615179](https://doi.org/10.5281/zenodo.25615179) · [Zenodo record](https://zenodo.org/records/25615180)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact fiber polytopes, interior unique recovery, central q-nomial collisions, cyclic moving sum

## Abstract

We determine the complete combinatorial fiber structure of the cyclic moving-sum operator H_(N, W): {0, 1, …, q − 1}^(N) → ℤ_(≥ 0)^(N), defined by (H_N,W x)_i = ∑_j=0^W-1 x_(i+j) N, for every alphabet size q ≥ 2 and all integers 1 ≤ W ≤ N. Setting d = gcd (N, W) and m = N/d, every signal x decomposes across the d residue classes modulo d into a zero-grounded pattern with class slacks s_(r)(x) ∈ {0, …, q − 1} and total floor sum T(x) = ∑_r=0^d-1 L_r(x). We prove that the exact fiber size of x is the restricted-composition coefficient [t^T(x)] _r=0^d-1(1 + t + … + t^s_r(x)), which depends only on (d, m, q) and is independent of W/d. Summing over all zero-grounded patterns yields three exact closed-form laws for all (q, N, W): (i) the exact number of distinct outputs is (q^(m) − (q − 1)^(m))^(d − 1)(q^(m) + (d − 1)(q − 1)^(m)); (ii) the exact number of uniquely recoverable inputs is 2(q^(m) − (q − 1)^(m))^(d) − B_(q)(m)^(d) + d(q − 2)^(m)B_(q)(m)^(d − 1), where B_(q)(m) = q^(m) − 2(q − 1)^(m) + (q − 2)^(m), revealing a genuinely non-binary class of interior uniquely recoverable signals for q ≥ 3 whose slack is isolated in a single residue class; and (iii) the maximum collision class size is the central q-nomial coefficient M_(q)(N, W) = [t^(⌊d(q − 1)/2⌋)](1 + t + … + t^(q − 1))^(d), yielding M_(q) = q at d = 2, M_(q) = ⌊(3q² + 1)/4⌋ at d = 3, and the exact d = 2 global Bayes error law E_(global, q)(2m, 2) = (1 − 1/q)^(N). All closed-form laws and full fiber histograms are independently cross-checked by a standalone exact-rational Python verifier across 16 exhaustive (q, N, W) ensembles (q ∈ {2, 3, 4, 5}).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-fiber-polytopes-interior-unique-recovery-reproduction-1.0.0.zip | 200,524 | `873c6e83d15d5879ff21fc0cfdc3122b77410689cef247f540914484c04ee5b7` | [Zenodo](https://zenodo.org/records/25615180/files/exact-fiber-polytopes-interior-unique-recovery-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-fiber-polytopes-interior-unique-recovery.pdf](Jung_2026_exact-fiber-polytopes-interior-unique-recovery.pdf) | 161,934 | `934511cb19cb40451ad1a9efae94080f333b2c70ca5d385a08c6c800aab97856` | [Zenodo](https://zenodo.org/records/25615180/files/Jung_2026_exact-fiber-polytopes-interior-unique-recovery.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `raw`, `verify_qary_cyclic_sum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_qary_cyclic_sum.py` (-ISB, -ISBO): `SUITE4_HIST_AND_WINDEP: w_indep_q3_6_2_vs_4=OK hist_3_6_3=[(1, 254), (2, 84), (3, 60), (4, 12), (5, 12), (6, 2), (7, 1)]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615180](https://doi.org/10.5281/zenodo.25615180) |

## Cite

```bibtex
@misc{jung25615179,
  author = {Jung, Henry Chan},
  title = {Exact Fiber Polytopes, Interior Unique Recovery, and Central q-Nomial Collisions for q-ary Cyclic Moving Sums},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615180}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
