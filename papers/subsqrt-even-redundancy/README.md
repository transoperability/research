# n0(2m) ≤ ⌈ 14/15 · 2^(m - 1/2) ⌉ at Even Redundancy: Linear-Depth Sieve and √(5/6) Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25755749](https://doi.org/10.5281/zenodo.25755749) · [All versions: 10.5281/zenodo.25314384](https://doi.org/10.5281/zenodo.25314384) · [Zenodo record](https://zenodo.org/records/25755749)

**Keywords:** binary linear codes, dual code, third-moment sieve, linear-depth scaling, even-redundancy barrier, parity dichotomy, Weighted Cauchy-Schwarz, sieve threshold, B2AGI, Transoperability, Theory of Transoperability, ToT, Weighted Cauchy--Schwarz

## Abstract

Let n₀(r) be the smallest integer such that no binary linear [n, n − r, d] code C with minimum distance d ≥ 3 and dual weight-3 codeword count A₃(C^(⟂)) ≥ n exists for any n ≥ n₀(r) (equivalently, no projective [n, r] binary linear code C^(⟂) has at least n weight-3 codewords). Prior fixed-depth (D = 10) third-moment sieves established the uniform all-redundancy frontier n₀(2m + 1) ≤ 2^(m) + 1 (m ≥ 4) and n₀(2m) ≤ ⌊2^(m − 1/2)⌋ + 3 (m ≥ 6), matching the scale K = 2^((r − 1)/2) up to an additive constant. Here we show that scaling the sieve depth linearly with block length, D = ⌊n/7⌋, breaks strictly below the 2^((r − 1)/2) barrier at even redundancy by a multiplicative constant: 1. Exact √(5/6) Sieve Threshold and Shared-Factor Phenomenon: Setting n = αK and D = βK (K = 2^(m − 1/2)), Case 1 requires β > α(1 − α²)/(2 − α²) while (t − δ)-preserving Strength-3 Case 3 requires 2α²(α − β) > α + 3β. Their exact intersection occurs at the unique optimal depth ratio β^(*)/α^(*) = 1/7 and exact linear-depth sieve threshold α^* = √(5/6) ≈ 0.912871 < 1, where both Case 1 and Case 3 share the identical leading factor (6α² − 5). Consequently (as an upper bound; no matching lower bound on n₀(2m) is proved here), limsup_m → ∞ n_0(2m)2^m - 1/2 ≤ (5)/(6) ≈ 0.912871, limsup_m → ∞ (n_0(2m))/(2^m) ≤ (5)/(12) ≈ 0.645497.2. Uniform Sub-2^((r − 1)/2) Infinite-Family Theorem: At α = 14/15 (6 ⋅ 14² − 5 ⋅ 15² = 51 > 0) and D = ⌊n/7⌋, every Case 1, Case 2, and Case 3 margin reduces to strictly positive shifted polynomials in (x, w) = (n − 1352, t − n) (where1352 = ⌈ {14}{15} · 2^{10.5} ⌉) and y = M − 2048 for all m ≥ 11, as Case 2 Branch 2c jumps from Θ(K²) to Θ(K³) dominance. Combining with the finite r = 20 certificate yieldsn_0(2m) ≤ ⌈ (14)/(15) · 2^m - 1/2 ⌉ m ≥ 10.3. Finite Exclusions and Uniform (α, m₀) Ladder: At r = 16, 18, 20, linear-depth certificates establish n₀(16) ≤ 175 < 2^(7.5) ≈ 181.02 (D = 21), n₀(18) ≤ 341 < 2^(8.5) ≈ 362.04 (D = 44), and n₀(20) ≤ 671 < 2^(9.5) ≈ 724.08 (D = 92). Along the same template, uniform refinements certify α = 37/40 (m ≥ 11, n₀(22) ≤ 1340), α = 23/25 (m ≥ 12, n₀(24) ≤ 2665), and α = 32/35 ≈ 0.914286 (m ≥ 14, n₀(28) ≤ 10593, via a re-derived Case 2 lower boundn > {16}{25}M), approaching{5/6}within 0.16%. 4. Structural Parity Dichotomy: At odd redundancy r = 2m + 1, the admissible Case 2 Branch 2a configuration (s = c = 0, z_(tot) = 2^(m) − 1) yields 2(total − S₂^(target)) = Mt(t − M) + εM(M − 1) ≤ 0 for all 1 ≤ t ≤ M − 1 (and = 0 at t = n = M, ε = 0) at every depth D ≥ 1, making n_(wall)(2m + 1) = 2^(m) a Case 2 subspace-rigidity wall that no sieve in the three-case partition of can break at any depth; at even redundancy r = 2m, irrationality ofM / {2} ∈ (M/2, M)forces Branch 2a to jump to z_(tot) ≥ M − 1 all the way down to M/2 + 5, which yields the multiplicative bound. The margins are proved conditional on the Case 2 identity and the Weighted Cauchy–Schwarz certificate of the companion preprints. Subsequent companion preprints lower the even-redundancy constant below{5/6}by modifying the Case 3 mechanism (see Open Questions); the{5/6} threshold here is exact for the untrimmed sieve of. All identities, shifted-polynomial certificates, and finite-interval checks are verified by a standalone, zero-division pure-integer Python script. Keywords: binary linear codes; dual code; third-moment sieve; linear-depth scaling; even-redundancy barrier; parity dichotomy; Weighted Cauchy–Schwarz; sieve threshold; B2AGI; Transoperability; Theory of Transoperability; ToT.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_subsqrt-even-redundancy.pdf |  | `ef33bbae8cb602893224341a0a4d7c1f3f0b3249af36284d9e8a465dbce7b3a6` | [Zenodo](https://zenodo.org/records/25755749/files/Jung_2026_subsqrt-even-redundancy.pdf?download=1) |
| subsqrt-even-redundancy-reproduction-1.0.6.zip |  | `68e93f9ae83121619073f9f781dd263ddede9ed29c0516484d4cc7a2e1664fb3` | [Zenodo](https://zenodo.org/records/25755749/files/subsqrt-even-redundancy-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_subsqrt_even_redundancy.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_subsqrt_even_redundancy.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25755749](https://doi.org/10.5281/zenodo.25755749) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25744635](https://doi.org/10.5281/zenodo.25744635) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25683502](https://doi.org/10.5281/zenodo.25683502) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25672262](https://doi.org/10.5281/zenodo.25672262) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648703](https://doi.org/10.5281/zenodo.25648703) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25549039](https://doi.org/10.5281/zenodo.25549039) |

## Cite

```bibtex
@misc{jung25314384,
  author = {Jung, Henry Chan},
  title = {n0(2m) ≤ ⌈ 14/15 · 2^(m - 1/2) ⌉ at Even Redundancy: Linear-Depth Sieve and √(5/6) Threshold},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25755749}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
