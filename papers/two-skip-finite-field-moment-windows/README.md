# Two-Skip Finite-Field Moment Windows, Two-Column Schur Singularity, Rank-2 Drop, and Closed-Form Dual-Coordinate Recovery

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25301359](https://doi.org/10.5281/zenodo.25301359) · [All versions: 10.5281/zenodo.25301358](https://doi.org/10.5281/zenodo.25301358) · [Zenodo record](https://zenodo.org/records/25301359)

**Keywords:** finite fields, two-skip moment windows, Schur polynomials, rank drop, dual coordinates, MDS codes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the contiguous and single-skip finite-field moment framework (Concept DOI 10.5281/zenodo.24898629) to two-skip gapped moment maps M_s,r_1,r_2,m(a) over F = 𝔽_(q) obtained by omitting two interior exponents s + r₁ and s + r₂ (1 ≤ r₁ < r₂ ≤ m) from a contiguous window {s, …, s + m + 1}. Three exact algebraic phenomena emerge that do not appear in single-skip windows. First, by a two-column Jacobi–Trudi Schur factorization, an m × m submatrix on distinct nonzero nodes a_(J) ⊂ F^(×) is invertible if and only if Δ_(J):= e_(m − r₁)(a_(J))e_(m + 1 − r₂)(a_(J)) − e_(m − r₁ + 1)(a_(J))e_(m − r₂)(a_(J)) ≠ 0, and its rank satisfies the exact rank-nullity law rank M_s,r_1,r_2,m(a_J) = m - 2 + rank H_r_1,r_2(a_J), permitting a genuine rank-2 drop whenever all four elementary symmetric entries of the 2 × 2 gap matrix H_(r₁, r₂)(a_(J)) vanish simultaneously. Second, whenever Δ_(J) ≠ 0, an explicit degree-(m + 1) recovery polynomial G_(i)(x) = Δ_(J)L_(i)(x) + (α_(i) + β_(i)x)P_(J)(x) cancels both x^(r₁) and x^(r₂) identically and recovers x_(i) in one shot without matrix inversion. Third, omitting two exponents partitions {0, …, m + 1} into three contiguous blocks, giving d_min(M_s,r_1,r_2,m) ≥ max(r_1, r_2-r_1-1, m+1-r_2)+1; the {m, m + 1} near-MDS/MDS dichotomy survives if and only if (r₁, r₂) ∈ {(1, 2), (m − 1, m)}, whereas split skips collapse below m, witnessed by {1, 6} ⊂ 𝔽₇^(×) at (m, r₁, r₂) = (3, 1, 3) with d_(min) = 2 < 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-skip-finite-field-moment-windows.pdf](Jung_2026_two-skip-finite-field-moment-windows.pdf) | 92,252 | `a86b4aedeffc17dcad251fef090b7d8ec34f96632258ff9728cdb9e1e8630ae9` | [Zenodo](https://zenodo.org/records/25301359/files/Jung_2026_two-skip-finite-field-moment-windows.pdf?download=1) |
| two-skip-finite-field-moment-windows-reproduction-1.0.0.zip | 100,844 | `ed984c52e476b9d9a090b36d8d1384d530ed084f950729ca2d18fe5552e16c57` | [Zenodo](https://zenodo.org/records/25301359/files/two-skip-finite-field-moment-windows-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `TWO_SKIP_MOMENT_PASS ast=(0, 0, 0, 0, 0, 0, 0) det=3576 rk_m1=408 rk_m2=2 rec=11976 mds=3 near_mds=6 sub_m=3 zero_drop=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301359](https://doi.org/10.5281/zenodo.25301359) |

## Cite

```bibtex
@misc{jung25301358,
  author = {Jung, Henry Chan},
  title = {Two-Skip Finite-Field Moment Windows, Two-Column Schur Singularity, Rank-2 Drop, and Closed-Form Dual-Coordinate Recovery},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25301359}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
