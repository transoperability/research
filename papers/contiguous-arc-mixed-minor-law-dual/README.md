# Contiguous-Arc Mixed-Minor Law, Dual-Pivot Product Identity, and Jacobi-Free Column Collapse for Signed m-Cycles

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25827313](https://doi.org/10.5281/zenodo.25827313) · [All versions: 10.5281/zenodo.25308907](https://doi.org/10.5281/zenodo.25308907) · [Zenodo record](https://zenodo.org/records/25827313)

**Keywords:** P0-matrices, principal pivot transform, Stone's conjecture, signed cycle, mixed principal minors, Jacobi identity, B2AGI, Transoperability, Theory of Transoperability, ToT, $P_0$-matrices

## Abstract

In the principal-pivot analysis of Stone’s conjecture (1981) for P₀-matrices, let M = (smallmatrix B & C R & D smallmatrix) be a block matrix whose leading block B = M[α] is a signed directed m-cycle (m ≥ 3) with edge weights B_(i, i + 1) = σ_(i) ∈ {±1} on ℤ_(m). Prior 2 × 2 mixed-minor analyses left many nonzero signed rows r_(k, •) ∈ {−1, 0, 1}⁴, including rows of support at least two, unresolved at m = 4 unless Cao’s Jacobi support restriction (three admissible positions {i, i − 1, i − 2}) is invoked: for a single nonzero entry at a fixed position j, 62 of the 80 nonzero rows satisfy all 2 × 2 mixed-minor inequalities for at least one choice of sign c_(j, k) ∈ {±1}, for every choice of edge signs (35/80 for each fixed sign separately, 8/80 for both signs); some nonzero column C_(•, k) ∈ {−1, 0, 1}⁴ (equivalently, by sign-homogeneity, some real column C_(•, k) ≠ 0) is compatible with all of them for 76/80 rows when det (B) = −1 and for 80/80 rows when det (B) = +1. Here we resolve all proper mixed principal minors det M[I ∪ {k}] and det M^(α)[I ∪ {k}] for I ⊊ ℤ_(m) across arbitrary cycle lengths m ≥ 3. First, we prove that every nonempty non-contiguous proper subset I ⊊ ℤ_(m) yields det M[I ∪ {k}] = det M^(α)[I ∪ {k}] = 0, whereas every contiguous arc A_(a → j) of length t ∈ {1, …, m − 1} (a ≠ j + 1) satisfies an exact monomial formula whose product with the complementary arc A_(j + 1 → a − 1)^(′) of length m − t in M^(α) obeys the Dual-Pivot Product Identity det M[A_(a → j) ∪ {k}] ⋅ det M^(α)[A_(j + 1 → a − 1)^(′) ∪ {k}] = det (B) (c_(j, k)r_(k, a))². Second, whenever det (B) = −1 (m ≥ 3), all-order mixed-minor nonnegativity reduces the admissible set from three positions to the single position j = i − 1, forcing c_(j, k)r_(k, a) = 0 for all a ≠ j + 1 and eliminating all signed rows of support |supp(r_(k, •))| ≥ 2 without Cao’s Jacobi support restriction; adding the minors through k of orders 1 and m + 1 closes that last position (d_(kk) = 0 and C_(•, k) = 0 whenever r_(k, •) ≠ 0). Third, when det (B) = +1 (m ≥ 3), we characterize surviving columns by an exact alternating-sign condition on ℤ_(m) {j + 1}, give explicit P₀-witnesses with full-support row r_(k, •) at m = 4, 5, and construct d_(kk) = 0 full-support P₀-witnesses for every m ≥ 3 and every sign vector with det (B) = +1 (verified for m = 3, …, 6).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_contiguous-arc-mixed-minor-law-dual.pdf |  | `e11f523aef004ec1fd7980f7723aeea6adfe859bfadc5f9ffa6990784560bfba` | [Zenodo](https://zenodo.org/records/25827313/files/Jung_2026_contiguous-arc-mixed-minor-law-dual.pdf?download=1) |
| contiguous-arc-mixed-minor-law-dual-reproduction-1.0.4.zip |  | `7fb37c6882f929ee11e5b5409635d0e368ec490ff1124d5a7b41e010aafb2547` | [Zenodo](https://zenodo.org/records/25827313/files/contiguous-arc-mixed-minor-law-dual-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CYCLE_ARC_PASS non_contig=132 arc_law=372 dual_pivot=186 collapse_m3=240 collapse_m4=1152 surv2x2=62/76/80 fixed_sign=35`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25827313](https://doi.org/10.5281/zenodo.25827313) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25656422](https://doi.org/10.5281/zenodo.25656422) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617495](https://doi.org/10.5281/zenodo.25617495) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548666](https://doi.org/10.5281/zenodo.25548666) |

## Cite

```bibtex
@misc{jung25308907,
  author = {Jung, Henry Chan},
  title = {Contiguous-Arc Mixed-Minor Law, Dual-Pivot Product Identity, and Jacobi-Free Column Collapse for Signed m-Cycles},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827313}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
