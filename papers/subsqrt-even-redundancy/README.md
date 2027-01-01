# Breaking the 2^((r-1)/2) Barrier at Even Redundancy: Linear-Depth Third-Moment Sieve, the Exact √(5/6) Sieve Threshold, and n0(2m) ≤ ⌈ 14/15 · 2^(m - 1/2) ⌉ for All m ≥ 10

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25648703](https://doi.org/10.5281/zenodo.25648703) · [All versions: 10.5281/zenodo.25314384](https://doi.org/10.5281/zenodo.25314384) · [Zenodo record](https://zenodo.org/records/25648703)

**Keywords:** binary linear codes, dual code, third-moment sieve, linear-depth scaling, even-redundancy barrier, parity dichotomy, Weighted Cauchy-Schwarz, sieve threshold, B2AGI, Transoperability, Theory of Transoperability, ToT, Weighted Cauchy--Schwarz

## Abstract

Let n₀(r) be the smallest integer such that no binary linear [n, n − r, d] code C with minimum distance d ≥ 3 and dual weight-3 codeword count A₃(C^(⟂)) ≥ n exists for any n ≥ n₀(r) (equivalently, no projective [n, r] binary linear code C^(⟂) has at least n weight-3 codewords). Prior fixed-depth (D = 10) third-moment sieves established the uniform all-redundancy frontier n₀(2m + 1) ≤ 2^(m) + 1 (m ≥ 4) and n₀(2m) ≤ ⌊2^(m − 1/2)⌋ + 3 (m ≥ 6), matching the scale K = 2^((r − 1)/2) up to an additive constant. Here we show that scaling the sieve depth linearly with block length, D = ⌊n/7⌋, breaks strictly below the 2^((r − 1)/2) barrier at even redundancy by a multiplicative constant: 1. Exact √(5/6) Sieve Threshold and Shared-Factor Phenomenon: Setting n = αK and D = βK (K = 2^(m − 1/2)), Case 1 requires β > α(1 − α²)/(2 − α²) while (t − δ)-preserving Strength-3 Case 3 requires 2α²(α − β) > α + 3β. Their exact intersection occurs at the unique optimal depth ratio β^(*)/α^(*) = 1/7 and exact linear-depth sieve threshold α^* = √(5/6) ≈ 0.912871 < 1, where both Case 1 and Case 3 share the identical leading factor (6α² − 5). Consequently (as an upper bound; no matching lower bound on n₀(2m) is proved here), limsup_m → ∞ n_0(2m)2^m - 1/2 ≤ (5)/(6) ≈ 0.912871, limsup_m → ∞ (n_0(2m))/(2^m) ≤ (5)/(12) ≈ 0.645497.2. Uniform Sub-2^((r − 1)/2) Infinite-Family Theorem: At α = 14/15 (6 ⋅ 14² − 5 ⋅ 15² = 51 > 0) and D = ⌊n/7⌋, every Case 1, Case 2, and Case 3 margin reduces to strictly positive shifted polynomials in (x, w) = (n − 1352, t − n) and y = M − 2048 for all m ≥ 11, as Case 2 Branch 2c jumps from Θ(K²) to Θ(K³) dominance. Combining with r = 20 yieldsn_0(2m) ≤ ⌈ (14)/(15) · 2^m - 1/2 ⌉ m ≥ 10.3. Finite Sub-2^((r − 1)/2) Exclusions: At r = 16, 18, 20, linear-depth certificates establish n₀(16) ≤ 175 < 181.02 = 2^(7.5) (D = 21), n₀(18) ≤ 341 < 362.04 = 2^(8.5) (D = 44), and n₀(20) ≤ 671 < 724.08 = 2^(9.5) (D = 92). 4. Structural Parity Dichotomy: At odd redundancy r = 2m + 1, the admissible Case 2 Branch 2a configuration (s = c = 0, z_(tot) = 2^(m) − 1) yields 2(total − S₂^(target)) = Mt(t − M) + εM(M − 1) ≤ 0 for all 1 ≤ t ≤ M − 1 (and = 0 at t = n = M, ε = 0) at every depth D ≥ 1, making n_(wall)(2m + 1) = 2^(m) an unbreakable Case 2 subspace-rigidity wall; at even redundancy r = 2m, irrationality ofM / {2} ∈ (M/2, M) forces Branch 2a to jump to z_(tot) ≥ M − 1 all the way down to M/2 + 5, unlocking the multiplicative breakthrough. All identities, shifted-polynomial certificates, and finite-interval checks are verified by a standalone, zero-division pure-integer Python script. Keywords: binary linear codes; dual code; third-moment sieve; linear-depth scaling; even-redundancy barrier; parity dichotomy; Weighted Cauchy–Schwarz; sieve threshold.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_subsqrt-even-redundancy.pdf](Jung_2026_subsqrt-even-redundancy.pdf) | 177,055 | `017cf01a6a6029b34c5836b036fe1d20be7c55dc2e89943709784eec0d760ae1` | [Zenodo](https://zenodo.org/records/25648703/files/Jung_2026_subsqrt-even-redundancy.pdf?download=1) |
| subsqrt-even-redundancy-reproduction-1.0.2.zip | 201,744 | `a65feee257b85a33d99874631dae02a645a8c3034b608dab8df46a89e65cfc59` | [Zenodo](https://zenodo.org/records/25648703/files/subsqrt-even-redundancy-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_subsqrt_even_redundancy.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_subsqrt_even_redundancy.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648703](https://doi.org/10.5281/zenodo.25648703) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25549039](https://doi.org/10.5281/zenodo.25549039) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314385](https://doi.org/10.5281/zenodo.25314385) |

## Cite

```bibtex
@misc{jung25314384,
  author = {Jung, Henry Chan},
  title = {Breaking the 2^((r-1)/2) Barrier at Even Redundancy: Linear-Depth Third-Moment Sieve, the Exact √(5/6) Sieve Threshold, and n0(2m) ≤ ⌈ 14/15 · 2^(m - 1/2) ⌉ for All m ≥ 10},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648703}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
