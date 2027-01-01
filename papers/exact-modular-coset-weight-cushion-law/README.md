# The Exact Modular-Coset Weight-Cushion Law, Single-Lift Full-Rank Realizability, and Zero-Exception Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25466884](https://doi.org/10.5281/zenodo.25466884) · [All versions: 10.5281/zenodo.25466883](https://doi.org/10.5281/zenodo.25466883) · [Zenodo record](https://zenodo.org/records/25466884)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, modular coset average, Bezout lift, full-rank realizability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

By the Exact Universal Asymptotic Height-Slope Law, two-block diagonal tuples p = (d, d) (d ≥ 2) are the unique multi-positive class attaining asymptotic weight-height slope (1)/(2) on the Lorentz cut-cone boundary. Whereas d ∈ {2, 3} exhibit strict-ceiling realizations H^(*)(d, d; q) = (Q + 1)/2 on Families I and II, Open Question 1 of asked whether a minimal-lift Bézout argument on v ∈ {1, …, d}^(s) closes the remaining gcd (Q, d) = 1 regime for all d ≥ 4 to establish H^(*)(d, d; q) ≤ ⌊Q/2⌋ without exception. We establish two structural theorems resolving the weight-cushion and multi-block single-lift mechanisms in full generality. First, we prove the Exact Modular-Coset Weight-Cushion Theorem (): for every d ≥ 4, s ≥ 2, and q ∈ ℤ_(≥ 2)^(s) with Q:= ∑_j=1^s q_j > 2d and gcd (Q, d) = 1, the modular coset 𝒞(q, d):= {v ∈ {1, …, d}^(s): ∑q_(j)v_(j) ≡ 0 (mod d)} has cardinality d^(s − 1), pairwise-coprime residual divisors g_(−j):= gcd ({q_(ℓ): ℓ ≠ j} ∪ {d}) satisfying _j=1^s g_-j | d, and exact average E_v ∈ C[∑ q_j v_j] = (1)/(2) d Q + (1)/(2)∑_j=1^s q_j g_-j. Consequently, there always exists v ∈ 𝒞(q, d) with S(v):= (1)/(d)∑ q_j v_j ≤ Q - 3 (explicitly via a single-coordinate lift v = 1_(s) + δe_(k) whenever some gcd (q_(k), d) = 1, and via the coset-mean bound ≤ (3)/(4) d Q < d(Q - 3) S_min ≤ Q - 4 when all gcd (q_(k), d) > 1, where necessarily d ≥ 6 and Q ≥ 13), guaranteeing a ±1 positive-weight shift inside ⌊Q/2⌋. Second, we prove the Single-Lift Full-Rank Strict-Floor Theorem (): whenever s ≥ 3 and a coprime coordinate q_(k) satisfies Q − q_(k) ≥ c (in particular, whenever min_(gcd (q_(k), d) = 1)q_(k) ≤ Q − d), the single-lift realization attains full rank 2 + s and H^(*)(d, d; q) ≤ ⌊Q/2⌋ unconditionally. A pure-rational standard-library verifier independently audits 48 exact coset-average identities, 501 single-lift full-rank certificates (d ∈ [4, 7], s ∈ [2, 4], 2d < Q ≤ 18), and 19 all-composite minimal-Bézout certificates (d ∈ {6, 10, 12}) with zero exceptions, plus a Case-B modular-collision falsification control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-modular-coset-weight-cushion-law-reproduction-1.0.0.zip |  | `04ccb0596929ade7e3961bf650d76a9b0242d767d182c3bccb97c83201a9f39e` | [Zenodo](https://zenodo.org/records/25466884/files/exact-modular-coset-weight-cushion-law-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-modular-coset-weight-cushion-law.pdf |  | `c3de43f9b28a7ba80dfaa40d4a4891048840ebd18bbf8db252a276db285c3eed` | [Zenodo](https://zenodo.org/records/25466884/files/Jung_2026_exact-modular-coset-weight-cushion-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_diag_floor.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_diag_floor.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466884](https://doi.org/10.5281/zenodo.25466884) |

## Cite

```bibtex
@misc{jung25466883,
  author = {Jung, Henry Chan},
  title = {The Exact Modular-Coset Weight-Cushion Law, Single-Lift Full-Rank Realizability, and Zero-Exception Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466884}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
