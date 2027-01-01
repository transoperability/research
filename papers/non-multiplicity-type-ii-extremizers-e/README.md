# Non-Multiplicity Type II Extremizers and Multi-Layer Depth Divergence on Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25721381](https://doi.org/10.5281/zenodo.25721381) · [All versions: 10.5281/zenodo.25467387](https://doi.org/10.5281/zenodo.25467387) · [Zenodo record](https://zenodo.org/records/25721381)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, Ap\'ery sets, embedding dimension, Cohen--Macaulay type, positive syzygy boxes, Cauchy--Lorentz Gram matrices

## Abstract

For a primitive numerical semigroup S = ⟨a₀ < ⋯ < a_(e − 1)⟩ of embedding dimension e and Cohen–Macaulay type t = |PF(S)|, the optimal ceiling-drop invariant Δ_(m)(S) at a minimal generator m = a_(k) satisfies the sharp Drop-2 embedding-dimension ceiling e ≤ max (t + 2, 2t − 1), partitioned by the modular dichotomy into Type I extremizers (C ≢ 0 (mod m), e = t + 2) and Type II extremizers (C ≡ 0 (mod m), e = 2t − 1 for t ≥ 4). Two structural questions remained open: whether infinite Type II extremizer families exist at non-multiplicity pivots m = a_(k) > a₀, and whether multi-layer Type I extremizers exist with unbounded Frobenius depth g_(F) → ∞ at every fixed type t ≥ 1. We resolve both questions affirmatively via two explicit two-parameter constructions. First, for every t ≥ 4 (p:= t − 1 ≥ 3) and depth s ≥ 1, setting q:= (s + 1)(t − 1) + 1 and m:= 2q, the semigroup N_(t, s):= ⟨m − p, …, m − 1, m, m + q − p, …, m + q − 1⟩ has non-multiplicity pivot m = a_(t − 1) > a₀ = m − (t − 1), e(N_(t, s)) = 2t − 1, t(N_(t, s)) = t, exact Type II Drop-2 extremality Δ_(m)(N_(t, s)) = 2, and quadratically growing Frobenius depth g_(F)(N_(t, s)) = (2s + 1)q ∼ 2(t − 1)s² → ∞. Second, for every t ≥ 1 and layer depth ℓ ≥ 1, setting a₀:= t + 3, the semigroup T_(t, ℓ):= ⟨a₀, ℓa₀ + 1, ℓa₀ + 2, ℓa₀ + 4, …, (ℓ + 1)a₀ − 1⟩ has e(T_(t, ℓ)) = t + 2, t(T_(t, ℓ)) = t, exact Type I Drop-2 extremality Δ_(m)(T_(t, ℓ)) = 2 at m = ℓa₀ + 1 > a₀, and linearly unbounded Frobenius depth g_(F)(T_(t, ℓ)) = (2ℓ − 1)(t + 3) + 3 → ∞. On explicit positive syzygy boxes V, both families exhibit sharp 0 → (m − 2) centrally punctured ceiling bursts with simultaneous rank-0 Cauchy–Lorentz Gram extinction over ℚ. An exhaustive g_(F) ≤ 18 census across all 1,654 primitive numerical semigroups certifies 240 Type I extremizer pairs with t ≥ 2 (218 exceeding depth t + 6; 31 further pairs have t = 1); extending the census through g_(F) ≤ 20 shows no non-multiplicity Type II pair with t ≥ 4 below g_(F) = 21 = g_(F)(N_(4, 1)), and extending through g_(F) ≤ 27 (47,510 semigroups) proves that the minimum Frobenius number for t ≥ 5 is g_(F) = 27, attained by exactly three pairs (all at m = 18).

Open question. Linear-depth non-multiplicity Type II extremizers: The family N_(t, s) achieves quadratic Frobenius depth g_(F)(N_(t, s)) = Θ(ts²) at fixed type t ≥ 4. Does any infinite family of non-multiplicity Type II extremizers (e = 2t − 1, m > a₀, Δ_(m) = 2, C ≡ 0 (mod m)) achieve linear depth g_(F) = Θ(tℓ) at fixed t ≥ 4, or does m > a₀ force quadratic growth?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_non-multiplicity-type-ii-extremizers-e.pdf |  | `6abdaa1992c9e73567e3a2457bd2672f733c9c1359e9d40abe332f497fcd41dc` | [Zenodo](https://zenodo.org/records/25721381/files/Jung_2026_non-multiplicity-type-ii-extremizers-e.pdf?download=1) |
| non-multiplicity-type-ii-extremizers-e-reproduction-1.0.3.zip |  | `0050423f39ec3d4ed4a1c74e4e43ef91711ff12f81c1c022a3dd33b25fe0494e` | [Zenodo](https://zenodo.org/records/25721381/files/non-multiplicity-type-ii-extremizers-e-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_nonmultextrem.py`, `verify_nonmultextrem.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonmultextrem.py` (-ISB, -ISBO): `ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25721381](https://doi.org/10.5281/zenodo.25721381) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677926](https://doi.org/10.5281/zenodo.25677926) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25481837](https://doi.org/10.5281/zenodo.25481837) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467388](https://doi.org/10.5281/zenodo.25467388) |

## Cite

```bibtex
@misc{jung25467387,
  author = {Jung, Henry Chan},
  title = {Non-Multiplicity Type II Extremizers and Multi-Layer Depth Divergence on Syzygy Boxes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25721381}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
