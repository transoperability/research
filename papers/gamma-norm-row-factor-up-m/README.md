# The rho(m) row-factor bound for m ≤ 69/200 and for 11/25 ≤ m ≤ 1/2 and failure of the Orlicz form near m = 1/2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25676856](https://doi.org/10.5281/zenodo.25676856) · [All versions: 10.5281/zenodo.25621882](https://doi.org/10.5281/zenodo.25621882) · [Zenodo record](https://zenodo.org/records/25676856)

**Keywords:** matrix permanent, entropy bounds, Gamma norm, Bernstein polynomials, interval arithmetic, computer-assisted proof, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a study of random-order entropy bounds for matrix permanents, Nguyen (arXiv:2612.40351v1) proved Gurvits and Samorodnitsky’s Conjecture 1.5 (Theorem 1.3) and re-derived Samorodnitsky’s Conjecture 2.3 (Theorem 1.4, earlier proved by Sra). Nguyen also formulated a piecewise row-factor formula ρ(m) in (1.8) with a √(2) cap for m > 1/3, proved its first branch for m ≤ 1/3 (Proposition 7.2, PDF p. 14), and asked in Open Problem 1 (Section 11, PDF p. 19) whether that branch remains valid up to m = 1/2. We prove that the first branch of (1.8) is valid for m ≤ 69/200 and for 11/25 ≤ m ≤ 1/2, where m = max_(j)a_(j), and determine all equality cases on these ranges. The range 69/200 < m < 11/25 remains open. In three short complementary results, we show that (i) the Orlicz form ∥a∥_(Γ) ≤ ρ(m)F(a) fails at the certified points m ∈ {0.47, 0.48, 0.49} and in a left neighborhood of m = 1/2 (logarithmic slope gap Δ ∈ [0.060843063, 0.060843063] > 0), (ii) for a 2-entry probability vector (a₁, a₂) the 2 × 2 circulant yields ℛ(a₁, a₂) = (a₁² + a₂²)^(1/2) alongside certified lower bounds on the ε^(3/2) excess at the unnormalized 3-entry nonnegative row vector (1/2, 1/2, ε) (ℛ evaluated as in (1.4) of; leaving Open Problem 5 open), and (iii) evaluating Nguyen’s 3 × 3 example yields C₃ ≥ 2.69577 alongside the corrected outside-ball exponential coefficient 2 × 10⁻⁶δ₀⁴ = 81/(5 ⋅ 10¹³) (leaving Open Problem 3 open).

Open question. Four questions remain open: (1) does the bound hold for 69/200 < m < 11/25? (2) determining the exact transition point where the Orlicz inequality ∥a∥_(Γ) ≤ ρ(m)F(a) first fails (with numerical failure already observed near 0.4645); (3) Open Problem 3 of [cited in the paper]: determining the exact value of C₃ ∈ [2.69577, 2^(3/2)); and (4) Open Problem 5 of [cited in the paper]: characterizing extremal row vectors and support minimality for general ℛ(a).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gamma-norm-row-factor-up-m-reproduction-1.0.7.zip |  | `9ff3a3e4af7bfd142149cc9cc3ac0f82978f8471118c193a49b9f20511339e70` | [Zenodo](https://zenodo.org/records/25676856/files/gamma-norm-row-factor-up-m-reproduction-1.0.7.zip?download=1) |
| Jung_2026_gamma-norm-row-factor-up-m.pdf |  | `0ab4676a10b49896f97d9ad9a32627e6cc92aeb569625de6731e40337f0b506e` | [Zenodo](https://zenodo.org/records/25676856/files/Jung_2026_gamma-norm-row-factor-up-m.pdf?download=1) |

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
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25676856](https://doi.org/10.5281/zenodo.25676856) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25672725](https://doi.org/10.5281/zenodo.25672725) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25661598](https://doi.org/10.5281/zenodo.25661598) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25644245](https://doi.org/10.5281/zenodo.25644245) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25642326](https://doi.org/10.5281/zenodo.25642326) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25640025](https://doi.org/10.5281/zenodo.25640025) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631851](https://doi.org/10.5281/zenodo.25631851) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621883](https://doi.org/10.5281/zenodo.25621883) |

## Cite

```bibtex
@misc{jung25621882,
  author = {Jung, Henry Chan},
  title = {The rho(m) row-factor bound for m ≤ 69/200 and for 11/25 ≤ m ≤ 1/2 and failure of the Orlicz form near m = 1/2},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25676856}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
