# Even-Redundancy Bounds for Binary Linear Codes via Coupled Trimmed Sieves

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25715728](https://doi.org/10.5281/zenodo.25715728) · [All versions: 10.5281/zenodo.25659381](https://doi.org/10.5281/zenodo.25659381) · [Zenodo record](https://zenodo.org/records/25715728)

**Keywords:** Binary linear codes, Dual code, Even redundancy, Half-stratum trimmed sieve, Coupled Cauchy-Schwarz, B2AGI, Transoperability, Theory of Transoperability, ToT, Coupled Cauchy--Schwarz, Additive-constant frontier

## Abstract

Let n₀(r) be the smallest integer such that no binary linear [n, n − r, d] code with minimum distance d ≥ 3 and dual weight-3 codeword count A₃(C^(⟂)) ≥ n exists for any n ≥ n₀(r) (equivalently, no projective [n, r] binary linear code C^(⟂) has at least n weight-3 codewords). At even redundancy r = 2m, the half-stratum trimmed linear-depth sieve established the exact leading sieve constant limsup_m → ∞ n_0(2m) / 2^m ≤ 1/√(3) and, at second order, yielded the universal bound ⌊ 2^m/√(3) ⌋ + 19 and a sharp (23)/(24)-density +18 dichotomy around the decoupled second-order apex c^(*) = 301/18 ≈ 16.7222. Here we show that the +19 / +18 barrier was an artifact of two decouplings in the Case 3 trimmed Cauchy–Schwarz estimate: discarding the internal-pair first-moment contribution ∑_k=0^δ p_k m_k in the discrepancy sum, and decoupling the upper-stratum count h = ∑_k=+1^δ n_k ≤ 5 between the left- and right-hand sides. Restoring both exact conservation laws cancels every internal pair p identically from the discrepancy sum (eliminating P_(max) completely) and yields ∑_(j ∈ J_(τ))(δ − k_(j))⁻¹ ≤ (n − ι − 2h + 6)/δ because τ + 1 = ⌊δ/2⌋ + 1 ≥ ⌈δ/2⌉ = δ − τ for all δ ≥ 1. Remarkably, h cancels identically from the leading O(n³) Case 3 coefficient, reducing the Case 3 constant from 129 to 63 and collapsing the second-order cancellation identity from 18c − 301 to 18c − 169 (apex c^(*) = 169/18 ≈ 9.3889, δ_(off)^(*) = −5/3). At c = 10, the open feasible wedge (−17/8, −3/4) has width 11/8 > 1, so the single depth threshold D(n) = ⌊(n − 1)/4⌋ − 1 places all four residue classes n mod 4 ∈ {0, 1, 2, 3} strictly inside the feasible wedge with zero exceptions. Combining uniform shifted-polynomial certificates for n ≥ 25 and m ≥ 7 with finite base closure for 1 ≤ m ≤ 6, we prove n_0(2m) ≤ ⌊ (2^m)/(√(3)) ⌋ + 11 for every integer m ≥ 1,cutting the universal additive constant by 8 columns, eliminating the{1}{24}exception class, and lowering the best finite even-redundancy bounds for the A₃(C^(⟂)) ≥ n class to n₀(14) ≤ 84, n₀(16) ≤ 158, n₀(18) ≤ 306, and n₀(20) ≤ 601 (improved by one column from the uniform +11 bound 602 via exact K² = 2^(2m − 1) certification). At c = 9, 18(9) − 169 = −7 < 0 leaves the coupled feasible wedge empty, so no single depth threshold makes both leading coefficients nonnegative universally for all m at once; nevertheless, for individual m with small fractional part{2^m/{3}}, exact K² = 2^(2m − 1) certification still closes at +10 for 32 of the 76 redundancies 5 ≤ m ≤ 80 (density 8/19 ≈ 0.421), 57 of the 156 redundancies 5 ≤ m ≤ 160 (density 19/52 ≈ 0.365), and 109 of the 316 redundancies 5 ≤ m ≤ 320 (density 109/316 ≈ 0.345; no m ∈ {5, …, 320} passes the same coefficient-positivity test at +9).

Open question. Open: Can a non-uniform stratum weighting λ_(k) in the Case 3 Cauchy–Schwarz step lower the Case 3 constant strictly below 63, unlocking a universal +10 (or smaller) additive constant for all m simultaneously, and what is the true asymptotic density of m admitting +10 closure under exact K² = 2^(2m − 1) (in particular, as the empirical density shifts from 32/76 = 8/19 ≈ 0.421 on 5 ≤ m ≤ 80 to 57/156 = 19/52 ≈ 0.365 on 5 ≤ m ≤ 160 and 109/316 ≈ 0.345 on 5 ≤ m ≤ 320 under the same … Start here: Optimize ∑_k=0^δ λ_k (δ - k)^-1 subject to ∑_k=1^δ k n_k = 3δ in Section (in the paper), and inspect the m = 10 exact-K² verification block in verify_coupled_half_stratum_even_wall.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-internal-pair-upper-stratum-coupling-reproduction-1.0.6.zip |  | `4e350530b7f0dae684543f75fb58f5c1df57c4372a27ebcfd596a0a612200fd9` | [Zenodo](https://zenodo.org/records/25715728/files/exact-internal-pair-upper-stratum-coupling-reproduction-1.0.6.zip?download=1) |
| Jung_2026_exact-internal-pair-upper-stratum-coupling.pdf |  | `a7ffb2bddd8be50c9783a58c97222310c6f19b1970aedfc73ccf691756e12ebe` | [Zenodo](https://zenodo.org/records/25715728/files/Jung_2026_exact-internal-pair-upper-stratum-coupling.pdf?download=1) |

## Machine check before release

- `verify_coupled_half_stratum_even_wall.py` (-ISB, -ISBO): `  m7_primal_A3C_ce           = n=134, A3(C)=2667`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25715728](https://doi.org/10.5281/zenodo.25715728) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25705953](https://doi.org/10.5281/zenodo.25705953) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25700360](https://doi.org/10.5281/zenodo.25700360) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25697824](https://doi.org/10.5281/zenodo.25697824) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25681780](https://doi.org/10.5281/zenodo.25681780) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25676447](https://doi.org/10.5281/zenodo.25676447) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25659382](https://doi.org/10.5281/zenodo.25659382) |

## Cite

```bibtex
@misc{jung25659381,
  author = {Jung, Henry Chan},
  title = {Even-Redundancy Bounds for Binary Linear Codes via Coupled Trimmed Sieves},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25715728}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
