# Block-Balance Ratio b2=1 and Matching-Count Barriers for Median Selection

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25846942](https://doi.org/10.5281/zenodo.25846942) · [All versions: 10.5281/zenodo.25819525](https://doi.org/10.5281/zenodo.25819525) · [Zenodo record](https://zenodo.org/records/25846942)

**Keywords:** deterministic median selection, block-balance promise, matching-count promise, comparison complexity, decision trees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the two Section 7.1 promise problems introduced by Qin and Sun (arXiv:2612.41261v1, 24 December 2026) for deterministic worst-case comparison complexity of median selection M(n). First, for the block-balance promise B_(t)(s) (s ≥ 2 even, t ≥ 1, ts + 1 keys; return the median and the set below it, deductions from the promise allowed), we prove ts ≤ B_(t)(s) for all even s ≥ 2 and t ≥ 1 and 2t ≤ B_(t)(2) ≤ 2t + 1 (with exact B₁(2) = 3 and B₂(2) = 5); if paths both to and from the median are additionally required, B_(t)^(2-sided)(s) ≥ ts + 1. This lowers the s = 2 asymptotic ratio from 3/2 to b₂ = 1 and, using Δ_s:= _t≥ 1(M(ts+1)-B_t(s))/(ts)≥ C-b_s together with Qin and Sun’s Theorem 1.1 lower-bound constant in (2.32000413, 2.32000414), sharpens the gap bound from Δ₂ > 0.82 to Δ₂ > 1.32000413. Second, writing V_(k)^(cert)(n) for the minimum worst-case comparisons to return the k-th smallest key together with lower-half leaf certification (whereas Qin and Sun’s V_(k)(n) omits leaf certification), we prove B_(t)(s) ≤ t(V_(s/2)^(cert)(s) + 1) + (s − 1) for all even s ≥ 2 and t ≥ 1. Exhaustive leaf-certifying decision trees give V₂^(cert)(4) ≤ 4 (an equality, classically; 24/24 permutations) and V₃^(cert)(6) = 8 (720/720 permutations; depth-7 unsolvable over 60 distinct answers), giving b₄ ≤ 5/4 (Δ₄ > 1.07000413) and b₆ ≤ 3/2 (Δ₆ > 0.82000413) for both the certified and original B_(t)(s). Third, we prove that any symmetric function f: [0, 1] → ℝ_(≥ 0) satisfying the pair-matching Bellman inequality of Proposition 7.4 at (α, γ) = (1/2, 1/6) and (1/3, 1/12) (with γ = r/n ∈ [0, α/2] and Δ = Δ_(match)) must obey f(1/2)≥ (5)/(2)+5Δ and f(1/3)≥ (7)/(3)+(14)/(3)Δ, attained identically by f_(Δ)(α) = (1 + 2Δ)(2 + min (α, 1 − α)), which moreover satisfies the full pair-matching Bellman inequality for all α ∈ (0, 1/2] and γ ∈ [0, α/2]. Fourth, we define (n,k):=min(3)/(2)n+(5)/(2)min(k,n-k), 2n+min(k,n-k) for k ≥ 1 (Ψ(n, 0):= 0), prove its universal pair-matching subadditivity and symmetry, note the exact O(1) odd-padding bound (2m,k)≤ (2m-1,k)+(7)/(2) which suffices for the limsup transfer ρ_(*) ≤ 1 + 2Δ_(match) on Qin and Sun’s uncertified V_(k)(n) recurrence, and identify the exact offset boundary against Qin and Sun’s Φ(n, k) = 2n + min {k − 1, n − k}: for 1 ≤ k ≤ n/2, strict improvement holds precisely for n − 3k > 2 (saving (n − 3k − 2)/2 > 0), whereas in 0 ≤ n − 3k ≤ 2 (for example n = 10, k = 3) Ψ exceeds Φ by at most 1. All finite exhaustions and exact rational identities are reproduced by the bundled pure-Python script verify.py. Keywords: deterministic median selection; block-balance promise; matching-count promise; comparison complexity; decision trees; B2AGI; Transoperability; Theory of Transoperability; ToT.

Open question. Exact complexity of B_(t)(4) and growth rate of b_(s). Is b₄ = 5/4 tight, or can cross-block comparisons reduce b₄ strictly below 5/4? More generally, does Conjecture 7.1 of [cited in the paper] (lim_(s → ∞)Δ_(s) = 0) hold?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_block-balance-ratio-b2-1-matching.pdf |  | `dd1a8509dfe0042f0559c2a11f9038db1d14ad592ae5c1726a1354a08498c70d` | [Zenodo](https://zenodo.org/records/25846942/files/Jung_2026_block-balance-ratio-b2-1-matching.pdf?download=1) |
| block-balance-ratio-b2-1-matching-reproduction-1.0.5.zip |  | `6c9538a2ca650353dbb5409dea819fccd2360f9b2f971a29dd04451d21e98fa8` | [Zenodo](https://zenodo.org/records/25846942/files/block-balance-ratio-b2-1-matching-reproduction-1.0.5.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFICATION_STATUS PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-01 | [10.5281/zenodo.25846942](https://doi.org/10.5281/zenodo.25846942) |
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25832662](https://doi.org/10.5281/zenodo.25832662) |
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25826319](https://doi.org/10.5281/zenodo.25826319) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25819526](https://doi.org/10.5281/zenodo.25819526) |

## Cite

```bibtex
@misc{jung25819525,
  author = {Jung, Henry Chan},
  title = {Block-Balance Ratio b2=1 and Matching-Count Barriers for Median Selection},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25846942}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
