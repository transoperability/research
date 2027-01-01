# Exact Finite-Threshold Global Constant for Balanced Two-Part Non-Diagonal Partitions, the 1/4 Limit, and the Grand Dichotomy on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25466840](https://doi.org/10.5281/zenodo.25466840) · [All versions: 10.5281/zenodo.25466839](https://doi.org/10.5281/zenodo.25466839) · [Zenodo record](https://zenodo.org/records/25466840)

**Keywords:** cut cone, Lorentz metric, weight height, non-diagonal partitions, block-triangular determinant, asymptotic 1/4 limit, dichotomy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Resolving Open Question 3 of, we determine the exact worst-case normalized weight height c^(*)(2^(r₁), 3^(r₂)):= sup_(q)H^(*)(2^(r₁), 3^(r₂); q)/max (P, Q) in closed form for all balanced two-part non-diagonal positive partitions p = (2^(r₁), 3^(r₂)) with r₁, r₂ ≥ 4 and total mass P = 2r₁ + 3r₂ ≥ 52 on the Lorentz cut-cone boundary. First, using a non-diagonal zero-negative-column block-triangular determinant lemma (), we prove that at q = (2, 2) the exact height is H^(*)(2^(r₁), 3^(r₂); 2, 2) = ⌈(2r₁ + 3S(r₂))/4⌉ for all r₁ ≥ 3, r₂ ≥ 2, r₁ + r₂ ≥ 6, where S(r₂) = r₂ for even r₂ and S(r₂) = r₂ + 1 for odd r₂ (). Second, across all negative partitions q = (q₁, …, q_(s)) (s ≥ 2, q_(j) ≥ 2) with Q = ∑_j=1^s q_j ≥ 5, we establish universal strict upper bounds below 1/4 in both the intermediate regime 5 ≤ Q ≤ P + 1 (via balanced tail distribution and a convexity bound ensuring max_(i)u_(i) ≤ min (W, 8)) and the large-mass regime Q ≥ P + 2 (via unit negative weights v = (1, …, 1) and exact determinant 2 _i=3^r(p_i - 1)_j=2^s(q_j - 1), yielding H^(*)/Q ≤ 1/(P − 4) + 2/Q ≤ 25/432 < 1/4;). Consequently, for every r₁, r₂ ≥ 4 with P ≥ 52, the global supremum c^(*)(2^(r₁), 3^(r₂)) is uniquely attained at q = (2, 2), equals ⌈(2r₁ + 3S(r₂))/4⌉/P ∈ [1/4, 1/4 + 3/(2P)], and satisfies lim_(r₁, r₂ → ∞)c^(*)(2^(r₁), 3^(r₂)) = 1/4 (). Combined with the unbalanced outlier barrier liminf_(M → ∞, odd)c^(*)(2^(r − 1), M) ≥ 1/2 of, this completes the Grand Dichotomy of non-diagonal multi-positive partitions on the Lorentz cut-cone boundary. All constructions, determinants, and parity obstructions are independently certified in exact rational arithmetic (2,728 checks, zero floats, zero failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-finite-threshold-global-constant-balanced.pdf |  | `dd7fa36352443b51815852c4c498a14675ed43befd0c339ac5ab590c96e9f8fd` | [Zenodo](https://zenodo.org/records/25466840/files/Jung_2026_exact-finite-threshold-global-constant-balanced.pdf?download=1) |
| exact-finite-threshold-global-constant-balanced-reproduction-1.0.0.zip |  | `ce7b8aa56999e6c91aadc8f966c68d742b528212551c97eaff1e5bab524b015d` | [Zenodo](https://zenodo.org/records/25466840/files/exact-finite-threshold-global-constant-balanced-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `make_fig.py`, `verify_balancedquarter.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_balancedquarter.py` (-ISB, -ISBO): `ALL_VERIFICATIONS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466840](https://doi.org/10.5281/zenodo.25466840) |

## Cite

```bibtex
@misc{jung25466839,
  author = {Jung, Henry Chan},
  title = {Exact Finite-Threshold Global Constant for Balanced Two-Part Non-Diagonal Partitions, the 1/4 Limit, and the Grand Dichotomy on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466840}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
