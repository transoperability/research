# Conditional scalar certification of the rho(m) row-factor bound up to m = 1/2 and failure of the Orlicz form near m = 1/2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25644245](https://doi.org/10.5281/zenodo.25644245) · [All versions: 10.5281/zenodo.25621882](https://doi.org/10.5281/zenodo.25621882) · [Zenodo record](https://zenodo.org/records/25644245)

**Keywords:** matrix permanent, entropy bounds, Gamma norm, Bernstein polynomials, interval arithmetic, computer-assisted proof, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a study of random-order entropy bounds for matrix permanents, Nguyen (arXiv:2612.40351v1) proved Gurvits and Samorodnitsky’s Conjecture 1.5 (Theorem 1.3) and re-derived Samorodnitsky’s Conjecture 2.3 (Theorem 1.4, earlier proved by Sra). Nguyen also formulated a piecewise row-factor formula ρ(m) in (1.8) with a √(2) cap for m > 1/3, proved its first branch for m ≤ 1/3 (Proposition 7.2, PDF p. 14), and asked in Open Problem 1 (Section 11, PDF p. 19) whether that branch remains valid up to m = 1/2. We certify the scalar inequalities that would complete an affirmative answer to that extension once the reduction steps of (Theorem 1.4 via Sra’s inequality in Regime A, Section 4 Lemmas 4.2–4.5 and Lemma 7.1 across both regimes, and the profile Φ in Regime B) are verified on m ∈ [1/3, 1/2]; that verification is not performed here. Conditionally on those reductions, for every probability vector a with m = max_(j)a_(j) ∈ (0, 1/2] we have ℛ(a) ≤ ρ(m)∏_(j)(1 − a_(j))^(1 − a_(j)), where ρ is the first line of (1.8), with equality for uniform-on-support vectors (in particular at (1/2, 1/2) and (1/3, 1/3, 1/3)); whether equality on m ∈ (1/3, 1/2] forces a = (1/2, 1/2) remains open. The interval [1/3, 1/2] is split into two overlapping regions certified by 110-bit binary fixed-point interval arithmetic and exact Bernstein positivity: Regime A (1/3 ≤ m ≤ 221/500 = 0.442) certifies G_(m)(r) > 0 on 5,120 interval boxes (2,048 derivative-bracket boxes on r ∈ [1/4, m] and 3,072 direct-evaluation boxes on r ∈ [0, 1/4]); Regime B (11/25 = 0.44 ≤ m ≤ 1/2) uses a tightened quadratic envelope d_tight(v) = 1 - (19)/(24)v + (1)/(7)v^2 and exact degree-9 and degree-4 Bernstein certificates (with endpoint constant d = 16/25 in the s ≤ 1/2 case). In three short complementary results, we show that (i) the Orlicz form ∥a∥_(Γ) ≤ ρ(m)F(a) fails at the certified points m ∈ {0.47, 0.48, 0.49} and in a left neighborhood of m = 1/2 (slope difference S_(GS) − S_(ρ) ∈ [0.060843063, 0.060843063] > 0), (ii) for a 2-entry probability vector (a₁, a₂) the 2 × 2 circulant yields ℛ(a₁, a₂) = (a₁² + a₂²)^(1/2) alongside certified lower bounds on the ε^(3/2) excess at 3-support (leaving Open Problem 5 open), and (iii) evaluating Nguyen’s 3 × 3 example yields C₃ ≥ 2.69577 alongside the corrected outside-ball exponential coefficient 2 × 10⁻⁶δ₀⁴ = 81/(5 ⋅ 10¹³) (leaving Open Problem 3 open).

Open question. Four questions remain open: (1) whether equality in ℛ(a) ≤ ρ(m)F(a) for m ∈ (1/3, 1/2] forces a = (1/2, 1/2) (since a uniform-on-support vector has max entry 1/k, making (1/2, 1/2) the sole uniform candidate on (1/3, 1/2]); (2) determining the exact transition point where the Orlicz inequality ∥a∥_(Γ) ≤ ρ(m)F(a) first fails (with numerical failure already observed near 0.4645); (3) Open Problem 3 of [cited in the paper]: determining the exact value of C₃ ∈ [2.69577, 2^(3/2)); and (4) Open …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_gamma-norm-row-factor-up-m.pdf](Jung_2026_gamma-norm-row-factor-up-m.pdf) | 152,163 | `642bd81ba425539c0857bfaf925250d9dec33b5d13ab196032fe0c9f0b9c3846` | [Zenodo](https://zenodo.org/records/25644245/files/Jung_2026_gamma-norm-row-factor-up-m.pdf?download=1) |
| gamma-norm-row-factor-up-m-reproduction-1.0.4.zip | 202,369 | `bfa58a7b46c466eef55f6ab086ce20f94387dd414ead8a782016b23488d4b3f4` | [Zenodo](https://zenodo.org/records/25644245/files/gamma-norm-row-factor-up-m-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `check_independent_permentropy.py`, `gamma-norm-row-factor-1.0.4.tex`, `nguyen_2612_40351_permanent_entropy.lean`, `verify_nguyen_2612_40351.py`, `verify_nguyen_2612_40351_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `nguyen_2612_40351_permanent_entropy.lean`: `'Nguyen261240351.regime_a_b_overlap_and_cover' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_nguyen_2612_40351_c99.c` (-O0, -O3): `SUMMARY: passed=60 failed=0 FNV1A_64=cf7cdef9dd1ff07e`
- `check_independent_permentropy.py` (-ISB, -ISBO): `SUMMARY fails=0`
- `verify_nguyen_2612_40351.py` (-ISB, -ISBO): `SUMMARY: passed=60 failed=0 FNV1A_64=cf7cdef9dd1ff07e`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25644245](https://doi.org/10.5281/zenodo.25644245) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25642326](https://doi.org/10.5281/zenodo.25642326) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25640025](https://doi.org/10.5281/zenodo.25640025) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631851](https://doi.org/10.5281/zenodo.25631851) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621883](https://doi.org/10.5281/zenodo.25621883) |

## Cite

```bibtex
@misc{jung25621882,
  author = {Jung, Henry Chan},
  title = {Conditional scalar certification of the rho(m) row-factor bound up to m = 1/2 and failure of the Orlicz form near m = 1/2},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25644245}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
