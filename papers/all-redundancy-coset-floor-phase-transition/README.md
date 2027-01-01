# Coset-Floor Phase Transition for Binary Covering Codes of Radius Three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25720079](https://doi.org/10.5281/zenodo.25720079) · [All versions: 10.5281/zenodo.25397277](https://doi.org/10.5281/zenodo.25397277) · [Zenodo record](https://zenodo.org/records/25720079)

**Keywords:** binary covering codes, covering radius 3, coset-floor sieve, phase transition, B2AGI, Transoperability, Theory of Transoperability, ToT, covering radius $3$, odd and even redundancy, $t$-adaptive parity cutoff, pure-integer certification

## Abstract

For binary linear codes of arbitrary redundancy r ≥ 1 (both odd and even) and covering radius R = 3, let k_r:= ⌊ √(2^r / 3) ⌋ and f_r:= √(2^r / 3) - k_r ∈ (0, 1). Recent work on the coset-floor linear-weight Cauchy–Schwarz sieve lowered the Case 3 leading constant from C₃ = 45 to its variationally optimal value C₃ = 42, establishing universal +8 exclusion for even redundancies r = 2m ≥ 14, +9 exclusion for even r = 2m ≥ 2 outside r = 6, and the first seven even-redundancy +7 records via two-level t-adaptive parity cutoffs. We lift the entire coset-floor sieve from even redundancies to all integer redundancies r ≥ 1 and determine its exact three-tier phase transition. First, we prove that n₀(r) ≤ k_(r) + 8 holds unconditionally for all r ∈ {1, …, 5} ∪ {13, 14, …} (starting at odd r = 13, n₀(13) ≤ 60, with r ∈ {4, 5} established by exact exhaustive search giving n₀(4) = 5 and n₀(5) = 10), and that n₀(r) ≤ k_(r) + 9 holds unconditionally for all r ≥ 1 with r ≠ 6, closing the finite gap r ∈ {7, …, 12} via exact all-t ≥ n pure-integer sieve certificates while certifying r = 6 as an explicit exception (n₀(6) ≥ 20 = k₆ + 16 > 13 = k₆ + 9) via concrete rank-6 parity-check matrices of lengths t ∈ {12, 13, 14, 16, 19} and covering radius 4. Second, across the 25 odd redundancies r ∈ {13, 15, …, 61}, we deliver twelve unconditional +7 finite records for n₀(r) (12/25 = 48.0%), beginning at n₀(17) ≤ 216 (the smallest redundancy r ≥ 13 for which the sieve certifies +7) and featuring a four-term consecutive run (r ∈ {17, 19, 21, 23}) and a six-term consecutive run (r ∈ {51, 53, 55, 57, 59, 61}); we prove that r = 29 (n = 13384, f₂₉ ≈ 0.479982, within 0.0200 of the sharp 1/2 ceiling) and r = 43 (n = 1712324, f₄₃ ≈ 0.437686) are uncertifiable by any static cutoff D ∈ ℤ, requiring t-adaptive switching. Third, we prove an exact cutoff-elimination identity showing that the +6 frontier is blocked identically for every f_(r) ∈ [0, 1) and every integer cutoff a ∈ ℤ, completing the sharp three-tier phase transition for the asymptotic leading-coefficient measure μ(Δ) on Ω = ℤ/4ℤ × [0, 1): μ(Δ ≥ 8) = 1, μ(Δ = 7) = 1/3, and μ(Δ ≤ 6) = 0. All 159 verification checks execute in pure arbitrary-precision integer arithmetic with zero floating-point operations.

Open question. Exact value of n₀(6): Remark (in the paper) establishes n₀(6) ≥ 20 = k₆ + 16 via the 19-column rank-6 counterexample S₁₉. Determining the exact value of n₀(6) (in particular, whether n₀(6) = 20 holds across all rank-6 subsets of 𝔽₂⁶ {0}) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| all-redundancy-coset-floor-phase-transition-reproduction-1.0.3.zip |  | `e698a5d6aac9acb95927499cc1d4ba998645ec95585158c3d47c3d920a673d48` | [Zenodo](https://zenodo.org/records/25720079/files/all-redundancy-coset-floor-phase-transition-reproduction-1.0.3.zip?download=1) |
| Jung_2026_all-redundancy-coset-floor-phase-transition.pdf |  | `32c63b2aa068e287c8c2ed48dd2b6817926ba054995c2a4ee7ff13a58e78a8d0` | [Zenodo](https://zenodo.org/records/25720079/files/Jung_2026_all-redundancy-coset-floor-phase-transition.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `REPRODUCIBILITY.md`, `SHA256SUMS`, `generate_figures.py`, `main.tex`, `verify_all_redundancy_phase_transition.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_all_redundancy_phase_transition.py` (-ISB, -ISBO): `FINAL_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25720079](https://doi.org/10.5281/zenodo.25720079) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677692](https://doi.org/10.5281/zenodo.25677692) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25490569](https://doi.org/10.5281/zenodo.25490569) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397278](https://doi.org/10.5281/zenodo.25397278) |

## Cite

```bibtex
@misc{jung25397277,
  author = {Jung, Henry Chan},
  title = {Coset-Floor Phase Transition for Binary Covering Codes of Radius Three},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25720079}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
