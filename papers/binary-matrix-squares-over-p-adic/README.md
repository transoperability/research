# Binary Matrix Squares Over p-Adic Integers and Teichmüller Lower Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25821400](https://doi.org/10.5281/zenodo.25821400) · [All versions: 10.5281/zenodo.25821399](https://doi.org/10.5281/zenodo.25821399) · [Zenodo record](https://zenodo.org/records/25821400)

**Keywords:** matrix squares, p-adic integers, residue rings, quadratic forms, Teichmuller congruence, Dold congruence, B2AGI, Transoperability, Theory of Transoperability, ToT, $p$-adic integers, Teichm\"uller congruence

## Abstract

Building on Li and Zhang’s Four Weighted Squares of Integral Matrices (arXiv:2612.45241v1, December 28, 2026; math.NT), we resolve the local binary classification of unit-weighted quadratic forms on M_(n)(ℤ_(p)) for all odd primes p ≥ 3 and all n ≥ 2: the form uX² + vY² (u, v ∈ ℤ_(p)^(×)) is universal on M_(n)(ℤ_(p)) if and only if n is even or ((-uv)/(p)) = +1. Whenever n is odd and ((-uv)/(p)) = -1, the scalar matrix pI_(n) fails to be representable even in M_(n)(ℚ_(p)); conversely, for even n = 2m, a degree-2 nilpotent perturbation of Frobenius rational canonical form yields a unipotent base solution whose Sylvester differential is invertible modulo p, lifting uniquely via Hensel’s Lemma. Separating the unweighted threshold s_(n)(R), universal unit-tuple threshold g_(n)^(all)(R), and existential unit-tuple threshold g_(n)^(∃)(R) from Lee’s pairwise-coprime integral threshold f(n) and Hardikar–Garge’s three-unit-weight notion, we determine all three invariants across every ℤ_(p) (p ≥ 2) and every ℤ/mℤ (m ≥ 2) except the explicitly bounded open regime of odd n ≥ 5 with 4 ∤ m and odd square prime divisors p² ∣ m (p ≡ 3 (mod 4) for s_(n); any odd p for g_(n)^(all)). Over ℝ, we prove −I_(n) is never a sum of two squares for odd n ≥ 1 while every scalar λI_(2m) and every matrix in M₂(ℝ) is representable (without claiming full universality on M_(2m)(ℝ) for 2m ≥ 4). Finally, generalizing Li–Zhang’s modulo-4 trace lemma to every prime p ≥ 2 via Dold’s congruence yields a Teichmüller trace obstruction and the exact lower bound f_(p)(n) ≥ 4 for all primes p ≥ 2 and all n ≥ 1 (without claiming finiteness of f_(p)(n) for p ≥ 3).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_binary-matrix-squares-over-p-adic.pdf |  | `2432fb60574f0f7777847024fb0acdaec6dc817564a3c023bea57bfaed345236` | [Zenodo](https://zenodo.org/records/25821400/files/Jung_2026_binary-matrix-squares-over-p-adic.pdf?download=1) |
| binary-matrix-squares-over-p-adic-reproduction-1.0.0.zip |  | `026e8f235676564d9d59d8c23760f5ee491cdd276873b4d9149c56568b72b878` | [Zenodo](https://zenodo.org/records/25821400/files/binary-matrix-squares-over-p-adic-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `BinaryMatrixSquaresPadic.lean`: `'BinaryMatrixSquaresPadic.thm20_unipotent_sylvester_invertible' depends on axioms: [propext, Quot.sound]`
- `verify_binary_matrix_squares_padic.c` (-O0, -O3): `PASS_ALL CHECKS=11710 M2_CLOSED=11296 M3_MOD9=11 COMP_F2_Z4=315 TEICH_MOD9=88`
- `verify_binary_matrix_squares_padic.py` (-ISB, -ISBO): `PASS_ALL CHECKS=11710 M2_CLOSED=11296 M3_MOD9=11 COMP_F2_Z4=315 TEICH_MOD9=88`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821400](https://doi.org/10.5281/zenodo.25821400) |

## Cite

```bibtex
@misc{jung25821399,
  author = {Jung, Henry Chan},
  title = {Binary Matrix Squares Over p-Adic Integers and Teichmüller Lower Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821400}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
