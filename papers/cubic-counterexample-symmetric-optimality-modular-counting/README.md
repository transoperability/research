# A Cubic Counterexample to Symmetric Optimality in Modular Counting at MOD7 and Matching Power-of-Two Limits

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25657461](https://doi.org/10.5281/zenodo.25657461) · [All versions: 10.5281/zenodo.25579258](https://doi.org/10.5281/zenodo.25579258) · [Zenodo record](https://zenodo.org/records/25657461)

**Keywords:** Boolean polynomials, modular counting, symmetric optimality, DFT-4, MOD7, cubic counterexample, power-of-two moduli, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The cubic polynomial P₃(y, t) = S₂(t) + S₂(y₁, y₂, y₃) S₁(t) over 𝔽₂ beats all 16 symmetric polynomials of degree at most 3 in correlation with MOD₇ for every n ≥ 13 (and also wins at n = 9 and n = 11, while losing at n = 6, 7, 8, 10, 12). This provides an explicit counterexample to the cubic symmetric-optimality conjecture in Section 1.4.1 of Ivanov, Pavlovic, and Viola (arXiv:2311.09370v1), complementing the fixed-angle cubic counterexample posted on 2026-12-15 (aiXiv:) by giving the explicit MOD₇ asymptotic ratio 1.09355584636… (reaching 1.0935558509 at n = 19), the threshold n = 13 from which every larger n wins, and the win/loss pattern for 6 ≤ n ≤ 12 (the value 1.0935558509 at n = 19 sits slightly above the limit due to denominator oscillation). Because Ivanov–Pavlovic–Viola Theorem 5 settles d = 2 (d < 2 is elementary) for ϕ ∈ [0, π/2] and large n, d = 3 is the lowest degree at which a separation can hold for all large n. There is no conflict with Section 8 of Ivanov–Pavlovic–Viola, which shows that a symmetric cubic part is worse than the optimal quadratic by a constant factor. We also record explicit higher-degree families with asymptotic separation ratios (floating-point dominant-mode evaluations; finite-n thresholds not certified) at actual moduli (MOD_(13, 14, 15, 31)), prove the upper bound 2/(rsin (π/r)) over all Boolean functions for power-of-two moduli r = 2^(k) ≥ 4 together with a self-contained matching symmetric lower bound for d ≥ r/2, and prove the exact r = 4 identity M_d(n,π/2) = 1/√(2) for every n ≥ 1. All finite cyclotomic checks, coefficient-pattern bounds, and rational brackets are verified by byte-identical pure-integer Python 3 and ISO C99 programs (TOTAL_FNV1A_=1e593653917ff772), with an independent 60-digit script (including a negative control) and a companion Lean 4 file.

Open question. First, the exact optimal correlation ratio for non-power-of-two moduli (such as MOD₃, MOD₅, and MOD₇) over all degree-d polynomials remains open. Second, for cubic polynomials at MOD₃ and MOD₅, it remains open whether any non-symmetric cubic polynomial beats all symmetric degree- ≤ 3 polynomials for large n; notably, the same polynomial P₃ fails in both cases, since mode k = 3 remains uniquely dominant (ρ₃ ≈ 0.965926 at MOD₃ and 0.987688 at MOD₅) and the two-mode ratio √(2)|A_3|/_3^3 evaluates … Start here. Run code/verify_modular_correlation.py (confirming TOTAL_FNV1A_=1e593653917ff772) and code/check_independent_modular_correlation.py to inspect the exact ℤ[ζ₇] norm gaps for n = 6, …, 30 and the asymptotic dominant-mode ratios in Table …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cubic-counterexample-symmetric-optimality-modular-counting.pdf |  | `af901c47aac695eb27c86eb80990234f109061b2e045e062388b1f87e3ca43a0` | [Zenodo](https://zenodo.org/records/25657461/files/Jung_2026_cubic-counterexample-symmetric-optimality-modular-counting.pdf?download=1) |
| cubic-counterexample-symmetric-optimality-modular-counting-reproduction-1.0.3.zip |  | `5f9b2a92ecd0fe411beb96690cc56eeaf44ab3aaf20196a1ae202a08b3c016ac` | [Zenodo](https://zenodo.org/records/25657461/files/cubic-counterexample-symmetric-optimality-modular-counting-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ModularCorrelation.lean`: `'HosseiniViolaSharpModularCorrelation.thm12_decoupled_prefix_no_go_and_excess' depends on axioms: [propext, Quot.sound]`
- `verify_modular_correlation.c` (-O0, -O3): `TOTAL_FNV1A_64=1e593653917ff772`
- `check_independent_modular_correlation.py` (-ISB, -ISBO): `HV Prop2 (calibrated) asym MOD3: 1.0048070137944902`
- `verify_modular_correlation.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=1e593653917ff772`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25657461](https://doi.org/10.5281/zenodo.25657461) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25635077](https://doi.org/10.5281/zenodo.25635077) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25622467](https://doi.org/10.5281/zenodo.25622467) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579259](https://doi.org/10.5281/zenodo.25579259) |

## Cite

```bibtex
@misc{jung25579258,
  author = {Jung, Henry Chan},
  title = {A Cubic Counterexample to Symmetric Optimality in Modular Counting at MOD7 and Matching Power-of-Two Limits},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25657461}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
