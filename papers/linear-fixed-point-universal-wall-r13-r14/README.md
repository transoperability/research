# Odd-Redundancy Subspace-Rigidity Wall and Threshold Windows for Binary Linear Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25719085](https://doi.org/10.5281/zenodo.25719085) · [All versions: 10.5281/zenodo.25310962](https://doi.org/10.5281/zenodo.25310962) · [Zenodo record](https://zenodo.org/records/25719085)

**Keywords:** subspace rigidity, redundancy threshold, relation-code sieve, Weighted Cauchy-Schwarz, non-monotone threshold, B2AGI, Transoperability, Theory of Transoperability, ToT, Weighted Cauchy--Schwarz

## Abstract

In the relation-code sieve framework for weight-3 codeword counts of binary linear codes, depth-D sieves combine a third-moment box-convexity functional (Case 1, c₁ > 0), a subspace-rigidity second-moment functional (Case 2, c₂ > 0), and exact relation-code dual-type elimination (δ ≤ D). Previous work at depth D = 9 observed an empirical Case-2 barrier (c₂ = 0) at r = 11, n = 32 and certified the sieve threshold n₀^(sieve)(12) ≤ 47. Here we elevate that single observation into a universal closed-form algebraic law and push the certified sieve-functional exclusion frontier at depth ≤ 9 two redundancies further to r = 13 and r = 14. First, we prove that for every odd redundancy r = 2m + 1 (m ≥ 3), the Case-2 subspace-rigidity excess at n = t = 2^(m) is non-positive for all depths D ≥ 1 via a zero-interior-residual witness satisfying T − S₂^(target) = 2^(m − 1)t(t − 2^(m)) = 0, and for m ≥ 4 it vanishes identically for all D ≥ 5, while the witness excess jumps by exactly +2^(2m) one column above at n = t = 2^(m) + 1 (T − S₂^(target) = 2^(m − 1)(t − 1)(t + 1 − 2^(m)) = 2^(2m), certified as the global minimum across m ∈ {4, …, 10} and D ∈ {5, 9, 15}, with D ≤ 4 counterexamples showing sharpness of D ≥ 5); for even redundancy r = 2m (m ≥ 4), the depth-independent wall lies lower at n = t = 2^(m − 1) + 5 with exact excess 2^(m − 2)(t − 1)(t + 1 − 2^(m)) < 0. Second, using the 18 dual types at δ = 9 and our zero-division Weighted Cauchy–Schwarz Certificate, we certify the depth- ≤ 9 sieve-functional exclusion thresholds n₀^(sieve)(13) ≤ 65 = 2⁶ + 1 (a 31-column drop from n₀^(2nd)(13) = 96, sharply attaining the Case-2 sieve wall +1, where c₂ = 0 at n = 64) and n₀^(sieve)(14) ≤ 93 (a 40-column drop from n₀^(2nd)(14) = 133). Third, we uncover and explain a non-monotone t-threshold window at r = 14, n = 92, D = 9: although the endpoint t = 92 clears Case 2 by +164,864, the arithmetic threshold 3t ≥ (92 − 63)(9 + 1) = 290 (t ≥ 97) unlocks subspace halving (z_(tot): 127 → 63), plunging c₂ from +196,608 at t = 96 to −6,356 at t = 97 and −6,478 at t = 98 before recovery to +1,580 at t = 99. All computational claims are certified by an independent, pure-integer, zero-division Python script with zero floating-point operations.

Open question. All-m global minimality of the +2^(2m) jump: Theorem (in the paper)(2) proves the closed-form witness excess T − S₂^(target) = 2^(2m) for all m ≥ 4 at n = t = 2^(m) + 1 and certifies it as the global minimum across m ∈ {4, …, 10} and D ∈ {5, 9, 15}. Does c₂(2m + 1, 2^(m) + 1, 2^(m) + 1, D) = 2^(2m) hold as the global minimum for all m ≥ 4 and all D ≥ 5?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-fixed-point-universal-wall-r13-r14-reproduction-1.0.4.zip |  | `713492e9c8b41fa0854f40a35750c43d48149246779937cd093425e75641810d` | [Zenodo](https://zenodo.org/records/25719085/files/linear-fixed-point-universal-wall-r13-r14-reproduction-1.0.4.zip?download=1) |
| Jung_2026_linear-fixed-point-universal-wall-r13-r14.pdf |  | `c330e9d8f9751260824e90e8f49dac45c0c4cfe94e5a66d688e08fc8a37919ca` | [Zenodo](https://zenodo.org/records/25719085/files/Jung_2026_linear-fixed-point-universal-wall-r13-r14.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_wall_r13_r14.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25719085](https://doi.org/10.5281/zenodo.25719085) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25676952](https://doi.org/10.5281/zenodo.25676952) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25509263](https://doi.org/10.5281/zenodo.25509263) |
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25398094](https://doi.org/10.5281/zenodo.25398094) |

## Cite

```bibtex
@misc{jung25310962,
  author = {Jung, Henry Chan},
  title = {Odd-Redundancy Subspace-Rigidity Wall and Threshold Windows for Binary Linear Codes},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25719085}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
