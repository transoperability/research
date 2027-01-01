# Exact Slack in the Lovász Determinant Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.12 · 2026-12-28 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25709240](https://doi.org/10.5281/zenodo.25709240) · [All versions: 10.5281/zenodo.24893701](https://doi.org/10.5281/zenodo.24893701) · [Zenodo record](https://zenodo.org/records/25709240) · [한국어](README_KO.md)

**Keywords:** Gram determinants, lattice reduction, Lovasz condition, deep insertion, integer lattice lift, exact arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, Lov\'asz condition

## Abstract

The classical determinant bound for the first vector of an LLL-reduced basis discards surplus at each adjacent Lovász comparison and each size-reduction step. We give an exact factorization of this slack in terms of consecutive Gram determinants, extending it to every leading prefix minor D_(k) and projected trailing block D_(n)/D_(k). We further decompose each adjacent ratio q_(i) = ℓ_(i)s_(i) into a Lovász swap surplus ℓ_(i) ≥ 1 and a size-reduction surplus s_(i) ≥ 1, showing that orthogonal or near-orthogonal adjacent steps yield certified determinant slack even when the Lovász condition is tight. Replacing the adjacent swap hypothesis with Schnorr–Euchner deep insertions, we prove a strict sub-unity barrier for every δ ∈ (1/4, 1): no δ-deep-LLL basis of rank n ≥ 3 can attain q₁ = ⋯ = q_(n − 1) = 1, and every length-2 window satisfies q_(i)(rq_(i + 1) + 1/4) ≥ 1. At the boundary δ = 1 (r = 3/4), this barrier vanishes and we construct exact rational LDL^(T) realizations attaining simultaneous deep-LLL equality across all pairs 1 ≤ i < j ≤ n. Extending this barrier to arbitrary spans, we prove that every δ-deep-LLL basis of sufficiently large rank must contain an adjacent pair exceeding 1/δ − ε, construct all-rank rational LDL^(T) realizations at q_(u) = 1/δ proving that 1/δ is sharp, and partition the basis into contiguous projected sub-blocks to upgrade the finite-rank ceiling into an exponential-in-n global determinant slack lower bound. Extending the deep-LLL analysis to relaxed (δ, η)-size reduction (|μ_j,t| ≤ < √(δ)), we prove that the sharp asymptotic ceiling 1/δ is strictly η-invariant while the finite-rank threshold shifts via r_(η) = δ − η². Finally, we lift every rational LDL^(T) realization to an explicit integer lattice basis in ℤ^(4n) via Lagrange’s four-square theorem, resolve intermediate ambient-dimension obstructions at m = n, n + 1, n + 2, and tighten the universal integer lattice lift to the sharp minimal ambient dimension ℤ^(n + 3) for every rank n ≥ 1 via Meyer’s theorem on indefinite five-variable rational quadratic forms, exhibiting an explicit all-rank δ-deep-LLL family in ℤ^(n + 3) that fails to embed in ℚ^(n + 2). We further extend the global projected sub-block slack bound to (δ, η)-deep-LLL and classify the exact minimal ambient dimension m_(min)(G) ∈ {n, n + 1, n + 2, n + 3} via Gram–Schmidt ambient invariance and quaternion 4-block collapse, showing that all four codimension regimes occur at n = 2 within the 1/δ-sharp deep-LLL family whereas (for square g₁) every rank n ≡ 0, 1 (mod 8) collapses to m_(min) = n. Finally, we completely classify the exact minimal ambient dimension m_(min)(n, δ) across all ranks n ≥ 1 and all rational δ ∈ (1/4, 1) in the 1/δ-sharp family via (⌊n/2⌋ mod 4) and the squarefree kernel c = sqfree(ab), proving a parity-8 codimension drop from n + 3 down to n + 2, n + 1, and n. Extending this classification to arbitrary rational initial norms g₁ (squarefree class s = sqfree(g₁)) and general (δ, η)-deep-LLL (ρ_(η) = r_(η)/δ = a/b, c^(′) = sqfree(sab)), we establish an exact Hasse–Witt criterion over the 8-cycle (t₁, t₂) = (⌈n/2⌉ mod 4, ⌊n/2⌋ mod 4), proving that only n ≡ 0 (mod 8) collapses unconditionally to m_(min) = n when s > 1, showing that when c = 1 the cycle is period-4 and collapses at n ≡ 0, 4 (mod 8) and an odd-prime (p = 3) codimension-3 obstruction at n = 5 (s = 2, c = 3). All identities and assumption-change theorems are verified in pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_lovasz-determinant-slack.pdf |  | `e49d27e3244e267a1bdd5daccdc51baee3a845f99270f2cfef7638ca466651da` | [Zenodo](https://zenodo.org/records/25709240/files/Jung_2026_lovasz-determinant-slack.pdf?download=1) |
| lovasz-determinant-slack-reproduction-1.0.12.zip |  | `a5509654f43a552cf87c83e91aa3d63eabc77dfd2fd89d41f6f5aa268a850b01` | [Zenodo](https://zenodo.org/records/25709240/files/lovasz-determinant-slack-reproduction-1.0.12.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `LOVASZ_SLACK_PASS bases=1125 profiles=121 equality=5 ldlt=48 d5_slack=6561/64 rejection_checks=4/4`
- `verify_ambient_classification.py` (-ISB, -ISBO): `AMBIENT_CLASSIFICATION_PASS gs_invariance=3 quat_collapse=7 n2_regimes=6 global_eta=2`
- `verify_deep_and_boundary.py` (-ISB, -ISBO): `DEEP_BOUNDARY_PASS sm=28 windows=4 boundary_n=5 d5_deep_pass=7 d5_deep_fail=3 rejection_checks=4/4`
- `verify_deep_ceiling.py` (-ISB, -ISBO): `DEEP_CEILING_PASS sharp_pairs=220 thresholds=8 neg_controls=8`
- `verify_eta_and_codimension.py` (-ISB, -ISBO): `ETA_CEILING_OK identity=140 extremal=204 neg_controls=6 CAUCHY_BINET_OK=4 HOUSEHOLDER_MOD8_OK=2 M5_WITNESSES_OK=2`
- `verify_general_hasse_witt_v110.py` (-ISB, -ISBO): `GENERAL_HASSE_WITT_PASS t12_cases=36 regimeA=8 regimeB=8 regimeC_n=8 regimeD_n=2,8 neg_controls=3`
- `verify_global_and_integer_lift.py` (-ISB, -ISBO): `GLOBAL_LIFT_PASS partition_checks=63 neg_controls=9 integer_lifts=15 min_ambient_d2=8 prose_e54=2`
- `verify_mod8_classification_v109.py` (-ISB, -ISBO): `MOD8_CLASSIFICATION_PASS realized=36 parity8_drops=1 obstructions=3`
- `verify_n_plus_3_lift.py` (-ISB, -ISBO): `N_PLUS_3_LIFT_PASS lifts=20 all_rank_min_witnesses=6 neg_controls=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.12 | 2026-12-28 | [10.5281/zenodo.25709240](https://doi.org/10.5281/zenodo.25709240) |
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25659062](https://doi.org/10.5281/zenodo.25659062) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984462](https://doi.org/10.5281/zenodo.24984462) |

## Cite

```bibtex
@misc{jung24893701,
  author = {Jung, Henry Chan},
  title = {Exact Slack in the Lovász Determinant Bound},
  year = {2026},
  version = {1.0.12},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25709240}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
