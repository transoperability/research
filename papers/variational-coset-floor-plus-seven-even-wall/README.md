# Variational Optimality of the Coset-Floor Barrier and Breaking the Plus-Eight Even-Redundancy Wall via Adaptive Parity Cutoffs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25677663](https://doi.org/10.5281/zenodo.25677663) · [All versions: 10.5281/zenodo.25398040](https://doi.org/10.5281/zenodo.25398040) · [Zenodo record](https://zenodo.org/records/25677663)

**Keywords:** binary covering codes, covering radius 3, even redundancy, variational optimality, Cauchy-Schwarz sieve, adaptive parity cutoff, coset-floor barrier, B2AGI, Transoperability, Theory of Transoperability, ToT, covering radius $3$, Cauchy--Schwarz sieve, $t$-adaptive parity cutoff, pure-integer certification

## Abstract

For binary linear codes of even redundancy r = 2m (m ≥ 1) and covering radius R = 3, the coset-floor linear-weight Cauchy–Schwarz sieve established the universal +8 even-redundancy sieve bound n₀(2m) ≤ k_(m) + 8 for all m ≥ 7, where k_m = ⌊ 2^m / √(3) ⌋ and f_m = 2^m / √(3) - k_m ∈ (0, 1), by lowering the Case 3 leading constant from C₃ = 45 to C₃ = 42. Two natural questions immediately arise: (i) can a nonlinear admissible soft-weight profile lower C₃ below 42 to unlock a universal +7 theorem across all f_(m) ∈ (0, 1), and (ii) how far can the +8 barrier already be broken at n = k_(m) + 7 without modifying C₃ = 42? We resolve both questions completely. First, we prove that C₃ = 42 is globally variationally optimal over all real weight profiles λ: (0, 1] → ℝ under the coset-floor constraint a_(x_(j)) ≥ 2k: completing the square in λ gives the pointwise lower bound P_CF(x, λ)/x ≥ -1 - (16)/(3)x + (4)/(3)x^2 for every real λ and x ∈ (0, 1), yielding C₃(λ) ≥ 42 without any differentiability assumption (and for differentiable λ(x) = 1 − αx + o(x), exact slope cancellation [x] P_(CF)(x, λ) = 6α − 4 + 3 − 6α = −1), while the elementary linear weight λ^(*)(x) = 1 − x achieves global optimality (P_(CF)(x, 1 − x) = −x − 4x² ≤ −x). Second, we break the +8 barrier at n = k_(m) + 7 via a two-level t-adaptive parity cutoff on the residue class n ≡ 0 (mod 4): choosing D(n) = (n − 4)/4 at even t = n (accessing C₁^(even) = 31) and stepping up to D(t) = n/4 for all t ≥ n + 1 triples the certified fractional-part ceiling on n ≡ 0 (mod 4) from 1/6 to 1/2, lifting the exact parameter-space measure of certified +7 exclusion on ℤ/4ℤ × [0, 1) from 5/24 (naive static ⌊n/4⌋) and 1/4 (optimal static D) to 1/3. Third, we certify uniform pure-integer shifted-polynomial exclusion for all n ≥ 150 (m ≥ 8) at margin δ = 1/12, and deliver the first seven unconditional finite +7 records across m ∈ {7, …, 30} (7/24 = 29.2%): n₀(20) ≤ 598, n₀(28) ≤ 9466, n₀(32) ≤ 37844, n₀(42) ≤ 1210798, n₀(46) ≤ 4843172, n₀(54) ≤ 77490648, and n₀(60) ≤ 619925138. We prove that m = 16 (n = 37844) and m = 27 (n = 77490648) are uncertifiable by any static cutoff D ∈ ℤ, establishing the strict necessity of t-adaptive switching at finite redundancies. All 317 verification checks execute in pure arbitrary-precision integer arithmetic with zero floating-point operations.

Open question. Two natural questions remain open. First, because the coset-floor lower bound C₃(λ) ≥ 42 is globally variationally optimal over all real soft-weight profiles, breaking the +8 barrier uniformly across all f_(m) ∈ (0, 1) (beyond the 1/3 parameter-space measure achieved by two-level t-adaptive parity cutoffs) requires new structural constraints beyond single-moment stratum weighting. Second, extending t-adaptive parity switching to higher covering radii (R ≥ 4) and odd redundancies remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_variational-coset-floor-plus-seven-even-wall.pdf |  | `01c9578adf34a80ae4eee5a56a867fe536cbae9cc7afdf6eb270764389faa1a0` | [Zenodo](https://zenodo.org/records/25677663/files/Jung_2026_variational-coset-floor-plus-seven-even-wall.pdf?download=1) |
| variational-coset-floor-plus-seven-even-wall-reproduction-1.0.2.zip |  | `f6ae7234898ad26b5fafb000ddff7b4f5c8eaed7cd49b9b3598fdaf094abe82f` | [Zenodo](https://zenodo.org/records/25677663/files/variational-coset-floor-plus-seven-even-wall-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `REPRODUCIBILITY.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_variational_plus_seven.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_variational_plus_seven.py` (-ISB, -ISBO): `FINAL_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677663](https://doi.org/10.5281/zenodo.25677663) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510032](https://doi.org/10.5281/zenodo.25510032) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398041](https://doi.org/10.5281/zenodo.25398041) |

## Cite

```bibtex
@misc{jung25398040,
  author = {Jung, Henry Chan},
  title = {Variational Optimality of the Coset-Floor Barrier and Breaking the Plus-Eight Even-Redundancy Wall via Adaptive Parity Cutoffs},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677663}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
