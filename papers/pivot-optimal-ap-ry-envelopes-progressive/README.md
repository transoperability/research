# Pivot-Optimal Apéry Envelopes and Progressive-Step Surplus Peeling for Arbitrary Coprime k-Tuples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25624727](https://doi.org/10.5281/zenodo.25624727) · [All versions: 10.5281/zenodo.25624726](https://doi.org/10.5281/zenodo.25624726) · [Zenodo record](https://zenodo.org/records/25624727)

**Keywords:** Frobenius problem, Apery set, pivot optimality, progressive surplus peeling, bounded multiplicities, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier Apéry-set bounded-multiplicity Frobenius window theorems fixed the pivot modulus at the smallest generator a₁ and imposed a single uniform surplus step threshold n₁a₁ ≥ G + a_(max)^(sur) − 1, where a_(max)^(sur) is the largest generator carrying positive surplus. We resolve both limitations simultaneously for arbitrary coprime k-tuples (a₁, …, a_(k)) (k ≥ 2, gcd (a₁, …, a_(k)) = 1). First, for any chosen pivot index p ∈ {1, …, k}, we sort the remaining generators in nondecreasing order a₍₁₎ ≤ … ≤ a_((k − 1)), define cumulative capacities B₀ = n_(p)a_(p) and B_(r) = B_(r − 1) + s_((r))a_((r)) with surplus s_((r)) = n_((r)) − m_((r))^((p)), and prove that replacing the uniform threshold with the progressive condition B_(r − 1) ≥ G + a_((r)) − 1 (for every r with s_((r)) > 0) suffices to cover the entire interior window [G, C₀ − G] ⊆ 𝒮₀ in O(k) constructive steps via descending induction and exact complementation Φ(i) = n − i. On the McNugget triple (6, 9, 20) with surplus (s₂, s₃) = (2, 2), this drops the required pivot multiplicity from n₁ = 11 to n₁ = 9 (saving 18.2% pivot capacity). Second, we refute the smallest-pivot heuristic by proving that the Apéry envelope M_(env)^((p)) = ∑_(j ≠ p)m_(j)^((p))a_(j) is non-monotone in a_(p): the middle pivot cuts M_(env) by 45.5% on (11, 12, 21) (85 vs. 156) and 43.0% on (11, 15, 18) (94 vs. 165), while the largest pivot is strictly optimal on (11, 16, 17) (102 vs. 107 vs. 165). A pure-integer dual-mode verifier checks 21 assertions across k ∈ {3, 4, 5} covering 352 interior integers and endpoints with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf](Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf) | 157,179 | `75d20c1a64760327206bc2b4509e9b9793e3ef6b2421ecb9648140958128458b` | [Zenodo](https://zenodo.org/records/25624727/files/Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf?download=1) |
| pivot-optimal-ap-ry-envelopes-progressive-reproduction-1.0.0.zip | 164,687 | `319b340f214c52638a3059caa669fc64f9a0bc1150270b81d802076350d77438` | [Zenodo](https://zenodo.org/records/25624727/files/pivot-optimal-ap-ry-envelopes-progressive-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq33.py` (-ISB, -ISBO): `SUMMARY PASSED=21 FAILED=0 PROG_CASES=9 WIN_INTS=352 PIVOT_CHECKS=4 SHARP_CHECKS=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624727](https://doi.org/10.5281/zenodo.25624727) |

## Cite

```bibtex
@misc{jung25624726,
  author = {Jung, Henry Chan},
  title = {Pivot-Optimal Apéry Envelopes and Progressive-Step Surplus Peeling for Arbitrary Coprime k-Tuples},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624727}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
