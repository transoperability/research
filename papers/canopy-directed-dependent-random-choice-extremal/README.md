# Canopy-Directed Dependent Random Choice and Extremal Bounds for Exact Hyperplane Covers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25843111](https://doi.org/10.5281/zenodo.25843111) · [All versions: 10.5281/zenodo.25819705](https://doi.org/10.5281/zenodo.25819705) · [Zenodo record](https://zenodo.org/records/25843111)

**Keywords:** exact hyperplane cover, Boolean hypercube, dependent random choice, Sauer-Shelah, signed canopy, q-ary grid, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish four structural, quantitative, and extremal results extending Tom Johnston’s proof (arXiv:2612.40891v1, 24 December 2026) that the exact hyperplane cover number ec (n) of the Boolean cube {0, 1}^(n) satisfies ec (n) ≤ 2000 ⋅ 2^(n)/n² for n ≥ 3000. First, by replacing general r-subset deletion in dependent random choice with direct unsigned-canopy counting and an unbalanced coordinate split, we prove an exact rational 7-bin schedule giving ec (n) ≤ 155 ⋅ 2^(n)/n² for all sufficiently large n (exact schedule integral 152.32; a numerical, uncertified optimisation suggests about 119.4), tighten the density-to-pattern bound uniformly to |A| ≥ n²/(114L) for L ≥ 1, L = o(n) and asymptotically to |A| ≥ (1 − o(1))c^(*)n²/L with 1/c^(*) ≈ 17.08 (rational witness 35/2), and prove exact invariance of c^(*) under k-factor products (k ≥ 2). Second, for signed canopies in {0, 1}^(N) we prove ex_(sc)(N, 3) = N + 1 (N ≠ 2) and ex_(sc)(2, 3) = 4, ex_(sc)(N, N) = 2^(N) − γ_(t)(Q_(N)) for N ≥ 3, product subadditivity, and an explicit 16-element witness W₅^(*) ⊆ {0, 1}⁵ with sc (W₅^(*)) = 3 whose tensor powers satisfy sc((W_5^*)^k) ≤ (3)/(5)N at density 2^((4/5)N), contrasted with the asymptotic sharpness of Sauer–Shelah for unsigned canopies. Third, building on Johnston’s Proposition 7 and Alon’s counting lower bound, we tighten the factorial denominator to obtain strict |A| < n²/L (for 1 ≤ L < n²) and ec (n) ≥ 2^(n)/(n² − nlog₂n + O(n)). Fourth, on q-ary grids {0, …, q − 1}^(n), we prove an exact interior-background affine obstruction for all q ≥ 3, a boundary-canopy intersection-pattern theorem for all q ≥ 2, and the two-sided asymptotic order ec_(q)(n) = Θ_(q)(q^(n)/n²) with ec_(q)(n) ≤ (342q² + o(1))q^(n)/n². No prior derivation of these results was found in a limited search of arXiv, Zenodo, and GitHub. All rational certificates, finite extremal checks, and q-ary separation witnesses are verified by a standalone exact-rational Python script.

Open question. Open questions. First, for δ ∈ (0, 1), let f_(sc)(δ):= liminf_(N → ∞)min_(|W| ≥ 2^((1 − δ)N))sc (W)/N. Theorem (in the paper) shows H₂⁻¹(1 − δ) ≤ f_(sc)(δ) and f_(sc)(1/5) ≤ 3/5 < 4/5; whether f_(sc)(δ) > H₂⁻¹(1 − δ) strictly for all δ ∈ (0, 1) remains open, and an improvement might lower the constant 155 via Proposition (in the paper). Second, having established ec_(q)(n) = Θ_(q)(q^(n)/n²) in Theorem (in the paper)(3), it remains open to determine the sharp dependence of the leading constant …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_canopy-directed-dependent-random-choice-extremal.pdf |  | `cd9d7c92afe822f4b511a8cf7b2fccc1c0f09d59458cf6356ce6ab94792eb505` | [Zenodo](https://zenodo.org/records/25843111/files/Jung_2026_canopy-directed-dependent-random-choice-extremal.pdf?download=1) |
| canopy-directed-dependent-random-choice-extremal-reproduction-1.0.2.zip |  | `6509cc6cbebc74b5d118f7b5ac70149352ae2de6b5f42997ff8dc82ea2a5e9cc` | [Zenodo](https://zenodo.org/records/25843111/files/canopy-directed-dependent-random-choice-extremal-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_exact_hyperplane_covers.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25843111](https://doi.org/10.5281/zenodo.25843111) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25829060](https://doi.org/10.5281/zenodo.25829060) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819706](https://doi.org/10.5281/zenodo.25819706) |

## Cite

```bibtex
@misc{jung25819705,
  author = {Jung, Henry Chan},
  title = {Canopy-Directed Dependent Random Choice and Extremal Bounds for Exact Hyperplane Covers},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25843111}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
