# Closed-Form Refined Plotkin Constants and a 4t - O(t^(2/3)) Asymmetric Lower Bound for Hamming-Weight Function-Correcting Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25627971](https://doi.org/10.5281/zenodo.25627971) · [All versions: 10.5281/zenodo.25580309](https://doi.org/10.5281/zenodo.25580309) · [Zenodo record](https://zenodo.org/records/25627971)

**Keywords:** function-correcting codes, binary asymmetric channels, Hamming weight, Plotkin bound, coding theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Hareesh K. and B. Sundar Rajan (arXiv:2612.37558v1, cs.IT, 36 pp.) study function-correcting codes for binary asymmetric channels (AFCCs) protecting the Hamming weight function. Following their basic Plotkin bound (Theorem 4) and refined Plotkin bound (Theorem 5, whose value we show below is capped below 3(t + 1)), they evaluate the pairwise constant S(M, t) for M = 2, 3 (Corollary 7, p. 23: S = t and S = 4t) and state in Remark 8 (p. 24, Section V-A) that “For M ≥ 4, we do not have a closed form for S.” We make two main contributions and carefully situate them beside prior symmetric bounds. First, we establish the exact closed form S(M, t) = ⌊(3M² − 4M + (M mod 2))/4⌋(t + 1) − M(M² − 1)/6 for 2 ≤ M ≤ t + 2 (extending our earlier note doi:10.5281/zenodo.25577961, which covered 2 ≤ M ≤ t + 1), which matches the brute-force minimum over the bounded search box (w₀ = 0, |w_(i)| ≤ t + 1; 16/16 small cases in the Python/C verifiers and 23/23 cases in the independent enumerator, whose box contains the two-level optimizer) and reproduces the Table V refined-bound column. Setting T = t + 1, we show that for both even and odd M the refined Plotkin lower bound peaks at 3T - 2√(8T/3) + O(1) (rather than 3T - √(8T/3)), reaching 14,773 at t = 5,000 and 59,542 at t = 20,000 when k + 1 meets the optimizing M. Second, using a weight-bucketed pigeonhole Plotkin argument, we prove an asymmetric lower bound of the form r_(asym)(k, t) ≥ 4t − O(t^(2/3)) for sufficiently large k. We do not claim a new upper bound: Ge, Xu, Zhang, and Zhang (arXiv:2502.16983, IEEE Trans. Inf. Theory 71(12), 2025) already proved symmetric Hamming-weight codes of redundancy 4t − ⌈log t⌉ (when t + 1 is a power of two, ≈ 4t for many t) alongside a symmetric lower bound of 4t - (4/3)√(6t+2) + 2 (for t ≥ 5, k > t). By Proposition 1 (p. 10) of arXiv:2612.37558v1, every symmetric code is also asymmetric, so combining our asymmetric lower bound with Ge et al.’s upper bound yields the asymptotic ratio r_(asym)(k, t)/t → 4 along the subsequence of t for which t + 1 is a power of two (and, along any sequence k = k(t) ≥ c t^(2/3), 4 ≤ liminf_(t)r_(asym)(k, t)/t ≤ limsup_(t)r_(asym)(k, t)/t ≤ 8 for general t: the lower bound is, and monotonicity in t with the next t^(′) ≤ 2t + 1 for which t^(′) + 1 is a power of two gives r_(asym)(k, t) ≤ r_(asym)(k, t^(′)) ≤ 4t^(′) − ⌈log t^(′)⌉). We also reconcile the three t = 5,000 benchmark numbers (16,740, 16,815, and 16,874, plus the distinct-weight refinement 16,883 and 71,518 at t = 20,000) with their exact (M, B, m) parameters and k conditions. Pure Python and ISO C99 verifiers match bit-for-bit (TOTAL_FNV1A_64=09d2577ab6ca39fd), an independent enumerator passes 6/6 checks, and the bundled Lean 4 file encodes 12 theorems (with explicitly disclosed scope limits; no Lean binary was present in our verification sandbox).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-refined-plotkin-constants-4t-reproduction-1.0.3.zip | 198,623 | `692006040a2057a67d89f384d8158f57cc823981c6c800ea13870ba7d5e80d3f` | [Zenodo](https://zenodo.org/records/25627971/files/closed-form-refined-plotkin-constants-4t-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_closed-form-refined-plotkin-constants-4t.pdf](Jung_2026_closed-form-refined-plotkin-constants-4t.pdf) | 150,218 | `d57dfefbf34ea40c53b917570827e3932603e51ba7739d3b5b1f20a3adb98e8b` | [Zenodo](https://zenodo.org/records/25627971/files/Jung_2026_closed-form-refined-plotkin-constants-4t.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AfccHammingWeight.lean`: `'ExactAsymmetricFCCHammingWeight.thm12_explicit_small_code_checks' depends on axioms: [propext]`
- `verify_afcc_hamming_weight.c` (-O0, -O3): `ALL_PASS`
- `check_independent_afcc_weight.py` (-ISB, -ISBO): `RESULT 6/6 PASS`
- `verify_afcc_hamming_weight.py` (-ISB, -ISBO): `ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25627971](https://doi.org/10.5281/zenodo.25627971) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617924](https://doi.org/10.5281/zenodo.25617924) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25608697](https://doi.org/10.5281/zenodo.25608697) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25580310](https://doi.org/10.5281/zenodo.25580310) |

## Cite

```bibtex
@misc{jung25580309,
  author = {Jung, Henry Chan},
  title = {Closed-Form Refined Plotkin Constants and a 4t - O(t^(2/3)) Asymmetric Lower Bound for Hamming-Weight Function-Correcting Codes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627971}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
