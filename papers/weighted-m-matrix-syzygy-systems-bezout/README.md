# Weighted M-Matrix Syzygy Systems, Bezout Conic Lattice Generation, and Unrestricted Positivity-Preserving Greedy Walks for Non-Symmetric and Higher-Dimensional Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25845786](https://doi.org/10.5281/zenodo.25845786) · [All versions: 10.5281/zenodo.25452488](https://doi.org/10.5281/zenodo.25452488) · [Zenodo record](https://zenodo.org/records/25845786)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted m-matrix syzygy systems, bezout conic lattice generation, unrestricted positivity-preserving greedy walks, numerical semigroups

## Abstract

Let a = (a₀, …, a_(s − 1)) ∈ ℤ_(≥ 1)^(s) (s ≥ 3) be a primitive tuple with gcd (a₀, …, a_(s − 1)) = 1, positive semigroup S₊(a) = {a ⋅ v: v ∈ ℤ_(≥ 1)^(s)}, and box sumset S_(V)(a) = {a ⋅ v: 1 ≤ v_(i) ≤ V_(i)} for a cap vector V ∈ ℤ_(≥ 1)^(s). We introduce weighted M-matrix syzygy systems in arbitrary dimension s ≥ 3: s integer vectors T₀, …, T_(s − 1) ∈ ker_(ℤ)(a) with diagonal (T_(i))_(i) = −c_(i) ≤ −2, off-diagonals (T_(i))_(j) = r_(ij) ≥ 0 (j ≠ i), a primitive positive weight vector w = (w₀, …, w_(s − 1)) ∈ ℤ_(≥ 1)^(s) satisfying weighted zero-sum balance ∑_i=0^s-1 w_i T_i = 0, and the cofactor identity (−1)^(i + j)M_(i, j)(T) = εw_(i)a_(j). Unlike unweighted balanced systems (w = 1), whenever w_(i) ≥ 2 the (s − 1)-subset {T_(j): j ≠ i} has strict index w_(i) > 1 in ker_(ℤ)(a); in particular, when min_(i)w_(i) ≥ 2, no (s − 1)-subset forms a ℤ-basis of ker_(ℤ)(a). We prove three main results. First, using a constructive Bézout multi-basis identity ∑_i=0^s-1 b_i w_i = 1, all s rays together generate ker_(ℤ)(a) and every z ∈ ker_(ℤ)(a) admits a nonnegative conic s-ray expansion z = ∑_j=0^s-1 α_j T_j (α_(j) ∈ ℤ_(≥ 0)) with 0 ≤ α_(k) ≤ w_(k) − 1 for some index k. Second, for every V ≥ c = (c₀, …, c_(s − 1)), full palindromic set equality S_(V)(a) = S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) holds across all integers via an Unrestricted Positivity-Preserving Greedy Walk that requires no omitted monotone coordinate: applying +T_(j) for any j ∈ {0, …, s − 1} with x_(j) > V_(j) preserves x ∈ ℤ_(≥ 1)^(s) and terminates in at most ∑_j=0^s-1 α_j steps. Third, when each c_(i) is minimal with c_(i)a_(i) ∈ ⟨a_(j): j ≠ i⟩, every face i is sharp at V_(i) = c_(i) − 1 and V_(j) ≥ r_(ij) + 1 (j ≠ i) via the canonical missing witness N_(i) = c_(i)a_(i) + ∑_(j ≠ i)a_(j). This strictly extends box completeness beyond symmetric Bresinsky semigroups to every non-symmetric 4- and 5-generator numerical semigroup admitting a weighted M-matrix syzygy system, including the exhibited families whose leave-one-out GCDs are all 1 and all-weights- ≥ 2 systems such as w = (2, 2, 3, 3), a = (15, 21, 13, 23); characterizing which non-symmetric semigroups admit such a system is left open. All theorems, 1,575 greedy walks, 34 boundary faces across all 8 curated systems, and full-rank cut-indicator lifts in the cut cone are certified by a standalone zero-float Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-m-matrix-syzygy-systems-bezout-reproduction-1.0.1.zip |  | `b64e7b06b08300a626521b4049c8872a5afb547e17c02174c1f5e8cd30ea9ace` | [Zenodo](https://zenodo.org/records/25845786/files/weighted-m-matrix-syzygy-systems-bezout-reproduction-1.0.1.zip?download=1) |
| Jung_2026_weighted-m-matrix-syzygy-systems-bezout.pdf |  | `7beda6474588c965678d753955cf08e35b710660bafd53200798507a0da02ced` | [Zenodo](https://zenodo.org/records/25845786/files/Jung_2026_weighted-m-matrix-syzygy-systems-bezout.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_weighted_mmatrix_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_weighted_mmatrix_frob.py` (-ISB, -ISBO): `ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25845786](https://doi.org/10.5281/zenodo.25845786) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452489](https://doi.org/10.5281/zenodo.25452489) |

## Cite

```bibtex
@misc{jung25452488,
  author = {Jung, Henry Chan},
  title = {Weighted M-Matrix Syzygy Systems, Bezout Conic Lattice Generation, and Unrestricted Positivity-Preserving Greedy Walks for Non-Symmetric and Higher-Dimensional Numerical Semigroups},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25845786}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
