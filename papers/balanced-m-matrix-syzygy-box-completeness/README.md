# Balanced M-Matrix Syzygy-Box Completeness, Monotone (s-1)-Ray Lattice Walks, and Full Palindromic Set Equality for Bresinsky and Higher-Dimensional Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25844006](https://doi.org/10.5281/zenodo.25844006) · [All versions: 10.5281/zenodo.25451448](https://doi.org/10.5281/zenodo.25451448) · [Zenodo record](https://zenodo.org/records/25844006)

**Keywords:** numerical semigroups, M-matrix syzygies, Bresinsky semigroups, Frobenius problem, box-restricted sumsets, cut cone, B2AGI, Transoperability, Theory of Transoperability, ToT, $M$-matrix syzygies

## Abstract

Let a = (a₀, …, a_(s − 1)) ∈ ℤ_(≥ 1)^(s) (s ≥ 3) be a primitive tuple with gcd (a₀, …, a_(s − 1)) = 1, positive semigroup S₊(a) = {a ⋅ v: v ∈ ℤ_(≥ 1)^(s)}, and box sumset S_(V)(a) = {a ⋅ v: 1 ≤ v_(i) ≤ V_(i)} for V ∈ ℤ_(≥ 1)^(s). We introduce the class of balanced M-matrix syzygy systems in arbitrary embedding dimension s ≥ 3: s integer kernel vectors T₀, …, T_(s − 1) ∈ ker_(ℤ)(a) satisfying (T_(i))_(i) = −c_(i) ≤ −2, (T_(i))_(j) = r_(ij) ≥ 0 for j ≠ i, zero-sum balance ∑_i=0^s-1 T_i = 0, and the primitive minor identity that the signed (s − 1) × (s − 1) minors of [T₀; …; T_(s − 2)] recover ±(a₀, …, a_(s − 1)). We prove three main results in full generality. First, for every omitted index k ∈ {0, …, s − 1}, {T_(j): j ≠ k} is a primitive ℤ-basis of ker_(ℤ)(a), so every z ∈ ker_(ℤ)(a) has a nonnegative (s − 1)-ray expansion z = ∑_(j ≠ k)α_(j)T_(j) (α_(j) ∈ ℤ_(≥ 0)) omitting one index k. Second, whenever V ≥ c = (c₀, …, c_(s − 1)), full palindromic set equality S_(V)(a) = S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) holds across all integers (including sporadic elements outside the palindromic Frobenius window I_(V)^(pal)(a)), realized by a constructive Monotone (s − 1)-Ray Lattice Walk that keeps coordinate k trapped in [1, V_(k)] and terminates in at most ∑_(j ≠ k)α_(j) steps. Third, when each c_(i) is minimal with c_(i)a_(i) ∈ ⟨a_(j): j ≠ i⟩, the threshold V ≥ c is coordinate-wise sharp on all s boundary faces: at every V with V_(i) = c_(i) − 1 and V_(j) ≥ r_(ij) + 1 (j ≠ i), the canonical witness N_(i) = c_(i)a_(i) + ∑_(j ≠ i)a_(j) belongs to the mirror intersection yet is strictly absent from S_(V)(a). As immediate consequences, the theorem covers every symmetric non-complete-intersection 4-generator Bresinsky numerical semigroup, and the exhibited non-complete-intersection 5-generator cyclic M-matrix families whose leave-one-out GCDs are all 1. Finally, we lift these exact thresholds to full-rank cut-indicator realizations in the cut cone CUT_(2T_(pos)) and exhibit sub-threshold boundary-face chamber extinction and revival. All finite-dimensional instances and witnesses are certified by a standalone zero-float Python verifier using exact integer, Apéry-set, and Bareiss determinant arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| balanced-m-matrix-syzygy-box-completeness-reproduction-1.0.1.zip |  | `345728e17e85f4bb39dc07a7a54452aedeb469a2b9e406a97483f58a4d50b3b2` | [Zenodo](https://zenodo.org/records/25844006/files/balanced-m-matrix-syzygy-box-completeness-reproduction-1.0.1.zip?download=1) |
| Jung_2026_balanced-m-matrix-syzygy-box-completeness.pdf |  | `34597161de53b08926339acb231d299cac7b52c1c3ff04b6f9665001eea40e57` | [Zenodo](https://zenodo.org/records/25844006/files/Jung_2026_balanced-m-matrix-syzygy-box-completeness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_mmatrixbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmatrixbox_frob.py` (-ISB, -ISBO): `ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25844006](https://doi.org/10.5281/zenodo.25844006) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25451449](https://doi.org/10.5281/zenodo.25451449) |

## Cite

```bibtex
@misc{jung25451448,
  author = {Jung, Henry Chan},
  title = {Balanced M-Matrix Syzygy-Box Completeness, Monotone (s-1)-Ray Lattice Walks, and Full Palindromic Set Equality for Bresinsky and Higher-Dimensional Numerical Semigroups},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25844006}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
