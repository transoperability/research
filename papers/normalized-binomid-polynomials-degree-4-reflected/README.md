# Normalized Binomid Polynomials of Degree 4 and Reflected Binomid Polynomials in Degrees 2–7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25718632](https://doi.org/10.5281/zenodo.25718632) · [All versions: 10.5281/zenodo.25651167](https://doi.org/10.5281/zenodo.25651167) · [Zenodo record](https://zenodo.org/records/25718632)

**Keywords:** binomid polynomials, generalized binomial coefficients, superadditivity, carry-defect automaton, reflected polynomials, Shapiro problem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A polynomial T ∈ ℚ[x] is binomid if T(k) ∈ ℤ for all k ∈ ℤ_(≥ 1) and the generalized binomial coefficients D_T(i,j) = (_k=1^i+j T(k))/(_k=1^i T(k)_k=1^j T(k)) are integers for all integers i, j ≥ 1 with T(k) ≠ 0. Normalized by T(1) = 1, Shapiro (2023, Theorem 26) classified degrees at most 2 (with the missing signed quadratic recorded in the Lean formalization google-deepmind/formal-papers-2023), and Voloshyn (2026, arXiv:2612.32680v1, Theorem 2.2) addressed Shapiro’s Open Problem 27 in this normalization by classifying degree 3. Conditional on Theorem 1.1 of Voloshyn’s unreviewed preprint arXiv:2612.32680v1, we prove two classification results: (1) there are exactly 24 normalized binomid polynomials of degree 4 (16 positive, 8 signed; 15 decomposable, 9 indecomposable, of which 4 have a double zero at 0), and each of the 24 is certified by the large-modulus test and small-prime carry-defect automata (we also observe that all 24 pass the hit-list test at every prime power M ≤ 200 and at M = 499,997); (2) the counts of normalized reflected binomid polynomials satisfying T(−1 − x) = (−1)^(deg T)T(x) in degrees 2 through 7 are 1, 1, 1, 1, 2, 3, where degree 7 is the first degree above 3 containing new reflected polynomials not arising as products of lower-degree reflected ones (both septics are indecomposable). We also record three concrete resolutions of follow-up questions: an indecomposable quintic with a triple zero at 0, two signed reflected polynomials in degree 11, and the failure of the higher-order Farey product family at T(2) for every 4 ≤ N ≤ 200. An independent box search (auxiliary scripts not bundled in this archive) over the 3.30 × 10⁹ integer-valued polynomials of degree at most 4 with T(0) = 0, T(1) = 1, |T(2)| ≤ 100, |T(3)| ≤ 1000, and |T(4)| ≤ 4100, assuming no factorization, finds no additional examples inside that box.

Open question. Is the multiplicity of the zero at 0 bounded among indecomposable normalized binomid polynomials? Across degrees 1 through 6, the observed maxima are 1, 1, 1, 2, 3, 3 (with degrees 5 and 6 computed by a single program). A companion question is whether new reflected polynomials (not products of lower-degree reflected ones) occur in infinitely many degrees.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_normalized-binomid-polynomials-degree-4-reflected.pdf |  | `c04bfd53b402eda70ec524f82545b6f44aacec7ad497c2afe97995f1daf51586` | [Zenodo](https://zenodo.org/records/25718632/files/Jung_2026_normalized-binomid-polynomials-degree-4-reflected.pdf?download=1) |
| normalized-binomid-polynomials-degree-4-reflected-reproduction-1.0.3.zip |  | `73f72c1ca11a3f3478a09b2279072d3e8c9311c7bcf56e6a299be6ddd3882820` | [Zenodo](https://zenodo.org/records/25718632/files/normalized-binomid-polynomials-degree-4-reflected-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `binomid_degree4_reflected.lean`: `'BinomidDegreeFour.T11_potential_theorem_nonvacuous' depends on axioms: [propext, Quot.sound]`
- `verify_binomid_degree4_reflected_c99.c` (-O0, -O3): `FNV1A_64=7f861498c2f6e57a`
- `verify_binomid_degree4_reflected.py` (-ISB, -ISBO): `FNV1A_64=7f861498c2f6e57a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25718632](https://doi.org/10.5281/zenodo.25718632) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25676038](https://doi.org/10.5281/zenodo.25676038) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25651168](https://doi.org/10.5281/zenodo.25651168) |

## Cite

```bibtex
@misc{jung25651167,
  author = {Jung, Henry Chan},
  title = {Normalized Binomid Polynomials of Degree 4 and Reflected Binomid Polynomials in Degrees 2–7},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25718632}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
