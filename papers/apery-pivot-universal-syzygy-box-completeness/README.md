# Apéry-Pivot Universal Syzygy-Box Completeness, O(1) Direct Witness Construction, and Sharp Floor Dominance for Arbitrary Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25666109](https://doi.org/10.5281/zenodo.25666109) · [All versions: 10.5281/zenodo.25454217](https://doi.org/10.5281/zenodo.25454217) · [Zenodo record](https://zenodo.org/records/25666109)

**Keywords:** numerical semigroups, Apéry set, Frobenius coin problem, palindromic set equality, sharp threshold, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let a = (a₀, …, a_(s − 1)) ∈ ℤ_(≥ 1)^(s) (s ≥ 2) be an arbitrary primitive integer tuple generating the positive numerical semigroup S₊(a) = {a ⋅ v: v ∈ ℤ_(≥ 1)^(s)}, and for a cap vector V ∈ ℤ_(≥ 1)^(s) let B(V) = _i=0^s-1 1, …, V_i and S_(V)(a) = {a ⋅ v: v ∈ B(V)}. While pairwise-circuit conformal rounding removes all structural hypotheses on a by certifying full palindromic set equality S_(V)(a) = 𝒫_(V)(a):= S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) at the universal cap V_(univ)(a) = 2Δ(a) − 1 with Δ_(q)(a) = ∑_(p ≠ q)a_(p)/gcd (a_(p), a_(q)), its coordinate caps scale as O(smax_(i)a_(i)) and its box volume grows rapidly with dimension. We replace the pairwise-circuit margin by an exact Apéry-Pivot construction that works for every primitive tuple a ∈ ℤ_(≥ 1)^(s) and every choice of pivot coordinate p ∈ {0, …, s − 1}. Let {u^((r))}_(r = 0)^(a_(p) − 1) ⊂ ℤ_(≥ 0)^(s) be any Apéry witness family for Ap(a, a_(p)) (so u_(p)^((r)) = 0), and set V_(j)^(Ap, p)(a):= 1 + max_(r)u_(j)^((r)) for j ≠ p. We prove that whenever V_(j) ≥ V_(j)^(Ap, p)(a) for all j ≠ p, the lower band S₊(a) ∩ [Σ₁(a), Σ₁(a) + V_(p)a_(p) − 1] and its mirror lie in S_(V)(a), and full palindromic set equality S_(V)(a) = 𝒫_(V)(a) holds whenever the sharp floor dominance condition V_p ≥ max (1, ⌊ (1)/(a_p) ∑_j ≠ p (V_j - 1) a_j ⌋) is satisfied. Moreover, V^(Ap, p)(a) ≤ Δ(a) componentwise for every primitive tuple and every pivot. After an O(s a_(p)log a_(p)) Apéry-table precomputation, witness construction drops from O(s) circuit rounding to O(1) arithmetic operations per query (one modulo, one integer division, and one table lookup, plus O(s) to write out the s coordinates), generators unused by the chosen Apéry witnesses pin to V_(j) = 1 (and the witnesses can always be chosen over a minimal generating subset—replacing a redundant generator by its minimal-subset expression cannot introduce the pivot coordinate, as that would contradict the minimality of w_(p)(r)—so that redundant generators are pinned), box volume compresses by factors up to 66,464,297,955/32 > 2.07 × 10⁹ in dimension s = 6, and the floor threshold is sharp to the single integer on non-M-matrix a = (6, 7, 8, 9) (s = 4) and a = (3, 5, 7, 11, 13) (s = 5).

Open question. The Apéry-Pivot framework exposes a clean algorithmic trade-off with pairwise-circuit rounding [cited in the paper]: when the smallest generator a₀ is moderate, precomputing Ap(a, a₀) yields an O(1)-arithmetic witness query oracle (plus O(s) output writing), satisfies V^(Ap, 0)(a) ≤ Δ(a) unconditionally (Proposition (in the paper)), and reduces the certified box volume by 4 to 9 orders of magnitude on the benchmarked tuples with s ≥ 4 (5.0× for s = 2 and 542.5× for s = 3), while attaining exact …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_apery-pivot-universal-syzygy-box-completeness.pdf |  | `a5cf4cb4554d8beb6116b5351d9cea40e235d1256376c7f71e6da09c5b7beb0e` | [Zenodo](https://zenodo.org/records/25666109/files/Jung_2026_apery-pivot-universal-syzygy-box-completeness.pdf?download=1) |
| apery-pivot-universal-syzygy-box-completeness-reproduction-1.0.3.zip |  | `555ca133416e5babebdd45dd1228a128b999a524f50e8d0fad0c89446272a656` | [Zenodo](https://zenodo.org/records/25666109/files/apery-pivot-universal-syzygy-box-completeness-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_aperypivot_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_aperypivot_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact Fraction arithmetic)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25666109](https://doi.org/10.5281/zenodo.25666109) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546673](https://doi.org/10.5281/zenodo.25546673) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511062](https://doi.org/10.5281/zenodo.25511062) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25454218](https://doi.org/10.5281/zenodo.25454218) |

## Cite

```bibtex
@misc{jung25454217,
  author = {Jung, Henry Chan},
  title = {Apéry-Pivot Universal Syzygy-Box Completeness, O(1) Direct Witness Construction, and Sharp Floor Dominance for Arbitrary Numerical Semigroups},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25666109}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
