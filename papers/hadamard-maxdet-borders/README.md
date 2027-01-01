# Asymptotically optimal bordering of doubled regular Barba matrices Research note

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25725597](https://doi.org/10.5281/zenodo.25725597) · [All versions: 10.5281/zenodo.24860150](https://doi.org/10.5281/zenodo.24860150) · [Zenodo record](https://zenodo.org/records/25725597) · [한국어](README_KO.md)

**Keywords:** Hadamard maximal determinant, Ehlich bound, Ehlich--Wojtas matrices, Schur complement, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the Hadamard maximal determinant problem in orders n ≡ 3 (mod 4), we add one row and one column to doubled regular Barba matrices of order 4q² + 4q + 2. Along primes q ≡ 3 (mod 4), explicit sign borders in the Brouwer–Whiteman realization give matrices whose determinant, divided by Ehlich’s bound, tends to 7^(7/2)/11³ ≃ 0.681813. This limit is the asymptotic ceiling for one-row, one-column borders of these cores; the maximal determinant itself may be larger. Explicitly, the finite-order ratio already exceeds 0.4126 at q = 3 (n = 51) under the six-block Ehlich bound, 0.5515 at q = 7 (n = 227), and 0.6303 at q = 19 (n = 1523), and we prove unconditionally that D(n)/E_n > 0.5515 > c√(2/π) for every prime q ≡ 3 (mod 4) with q ≥ 7. For every doubled regular Barba core of order m = 2p with odd p, odd block sums sharpen the general one-border ceiling from m/√(m-2) to |A^- Tv|_1 ≤ √(m(m+1)/(m-1)). For every odd prime power q, permutation averaging gives an asymptotic lower coefficient of approximately 0.544008 and a ratio above 0.519 for every odd prime power q ≥ 3 (exceeding 0.6359 at q = 3, 0.6039 at q = 5, and 0.5883 at q = 7). Along the doubled Brouwer orders the earlier coefficient was 7^(7/2)/(2 ⋅ 11³) ≃ 0.340906 (Neubauer and Radcliffe); Browne, Egan, Hegarty and Ó Catháin obtained approximately 0.482 along a different family of orders. Along the prime subsequence we sharpen the convergence rate to the asymptotically sharp bound L(q) > c(1 − 3/(2q)) for all q ≥ 3, a matching seven-block lower bound on E_(m + 1) yields a universal finite-m one-border upper bound U(q) for n = m + 1 ≥ 63 satisfying |det X|/(cE_(m + 1)) ≤ U(q)/c < 1 + 1/(2q) + 1/(2q²) at m = 4q² + 4q + 2, and both bounds are bracketed to third order by L(q)/c < 1 − 3/(2q) + 7/(4q³) and U(q)/c > 1 + 1/(2q) + 1/(2q²) − 7/(16q³) for all q ≥ 3. We also give five sign-matrix witnesses of orders 7, 11, 15, 19, 27 obtained by bordering circulant Ehlich–Wojtas cores, and determine by exhaustive column search the exact one-border optima at all five orders (576,294,912,370,262,016,743,029,342,208, and 11,102,185,620,561,199,104). Keywords: Hadamard maximal determinant, Ehlich bound, Ehlich–Wojtas matrices, Schur complement, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Two questions remain open. First, does the exact one-border optimum over doubled regular Barba cores continue to track the third-order envelope U(q)/c = 1 + 1/(2q) + 1/(2q²) − O(1/q³) for larger prime orders q ≥ 11, and what is the sharp coefficient of the q⁻³ term? Second, can the exhaustive orbit-reduction search at m = 26 be extended to m = 38 (n = 39) or higher without relying on heuristic cuts?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| hadamard-maxdet-borders-reproduction-1.0.10.zip |  | `656aa5e67dad11ec2cff23fa84d1df9b500ce2b257a45185b2b1cacc408a2c61` | [Zenodo](https://zenodo.org/records/25725597/files/hadamard-maxdet-borders-reproduction-1.0.10.zip?download=1) |
| Jung_2026_hadamard-maxdet-borders.pdf |  | `1c4ac046143be64767756406d2d9043b26ef52eb63776ea5da019e682cf4bfa9` | [Zenodo](https://zenodo.org/records/25725597/files/Jung_2026_hadamard-maxdet-borders.pdf?download=1) |

## Machine check before release

- `HadamardMaxDet3Mod4_0544.lean`: `'HadamardMaxDet3Mod4.ew_row_norm_cleared_arithmetic' depends on axioms: [propext, Quot.sound]`
- `test_ew_bordering_3mod4_20261205.py` (-ISB, -ISBO): `n= 43 (m=42, ok=True, sa=1, sb=9): avg_alpha=0.8085 (ratio=0.6540), best_alpha=0.9010 (ratio=0.7168)`
- `verify_hadamard_all_primes_and_ceiling.py` (-ISB, -ISBO): `ALL_PRIME_AND_CEILING_PASS`
- `verify_hadamard_bounds.py` (-ISB, -ISBO): `PASS exact finite endpoint and scalar inverse Gram checks`
- `verify_hadamard_ew_border_exact_20261205.py` (-ISB, -ISBO): `PASS five printed determinants, Gram identities, and Schur complements`
- `verify_hadamard_exact_fraction_threshold_20261205.py` (-ISB, -ISBO): `EXACT FRACTION THRESHOLD + 3 NEGATIVE CONTROLS: ALL PASS`
- `verify_hadamard_optima_and_rate_106.py` (-ISB, -ISBO): `ALL_106_CHECKS_PASS`
- `verify_hadamard_paley.py` (-ISB, -ISBO): `PASS four Paley replays, finite-q subsequence bounds, and seven-block upper bound`
- `verify_m18_optimum_and_sharp_envelope_107.py` (-ISB, -ISBO): `ALL_107_CHECKS_PASS`
- `verify_m26_optimum_and_third_order_108.py` (-ISB, -ISBO): `ALL_108_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-29 | [10.5281/zenodo.25725597](https://doi.org/10.5281/zenodo.25725597) |
| 1.0.9 | 2026-12-27 | [10.5281/zenodo.25673842](https://doi.org/10.5281/zenodo.25673842) |
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25666348](https://doi.org/10.5281/zenodo.25666348) |
| 1.0.3 | 2026-12-09 | [10.5281/zenodo.24985499](https://doi.org/10.5281/zenodo.24985499) |

## Cite

```bibtex
@misc{jung24860150,
  author = {Jung, Henry Chan},
  title = {Asymptotically optimal bordering of doubled regular Barba matrices Research note},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725597}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
