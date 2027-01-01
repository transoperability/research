# Non-Multiplicity Type II Extremizers (e = 2t - 1) and Multi-Layer Type I Depth Divergence (e = t + 2) on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25481837](https://doi.org/10.5281/zenodo.25481837) · [All versions: 10.5281/zenodo.25467387](https://doi.org/10.5281/zenodo.25467387) · [Zenodo record](https://zenodo.org/records/25481837)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, Ap\'ery sets, embedding dimension, Cohen--Macaulay type, positive syzygy boxes, Cauchy--Lorentz Gram matrices

## Abstract

For a primitive numerical semigroup S = ⟨a₀ < ⋯ < a_(e − 1)⟩ of embedding dimension e and Cohen–Macaulay type t = |PF(S)|, the optimal ceiling-drop invariant Δ_(m)(S) at a minimal generator m = a_(k) satisfies the sharp Drop-2 embedding-dimension ceiling e ≤ max (t + 2, 2t − 1), partitioned by the modular dichotomy into Type I extremizers (C ≢ 0 (mod m), e = t + 2) and Type II extremizers (C ≡ 0 (mod m), e = 2t − 1 for t ≥ 4). Two structural questions remained open: whether infinite Type II extremizer families exist at non-multiplicity pivots m = a_(k) > a₀, and whether multi-layer Type I extremizers exist with unbounded Frobenius depth g_(F) → ∞ at every fixed type t ≥ 1. We resolve both questions affirmatively via two explicit two-parameter constructions. First, for every t ≥ 4 (p:= t − 1 ≥ 3) and depth s ≥ 1, setting q:= (s + 1)(t − 1) + 1 and m:= 2q, the semigroup N_(t, s):= ⟨m − p, …, m − 1, m, m + q − p, …, m + q − 1⟩ has non-multiplicity pivot m = a_(t − 1) > a₀ = m − (t − 1), e(N_(t, s)) = 2t − 1, t(N_(t, s)) = t, exact Type II Drop-2 extremality Δ_(m)(N_(t, s)) = 2, and quadratically growing Frobenius depth g_(F)(N_(t, s)) = (2s + 1)q ∼ 2(t − 1)s² → ∞. Second, for every t ≥ 1 and layer depth ℓ ≥ 1, setting a₀:= t + 3, the semigroup T_(t, ℓ):= ⟨a₀, ℓa₀ + 1, ℓa₀ + 2, ℓa₀ + 4, …, (ℓ + 1)a₀ − 1⟩ has e(T_(t, ℓ)) = t + 2, t(T_(t, ℓ)) = t, exact Type I Drop-2 extremality Δ_(m)(T_(t, ℓ)) = 2 at m = ℓa₀ + 1 > a₀, and linearly unbounded Frobenius depth g_(F)(T_(t, ℓ)) = (2ℓ − 1)(t + 3) + 3 → ∞. On explicit positive syzygy boxes V, both families exhibit sharp 0 → (m − 2) centrally punctured ceiling bursts with simultaneous rank-0 Cauchy–Lorentz Gram extinction over ℚ. An exhaustive g_(F) ≤ 18 census across all 1,654 primitive numerical semigroups further certifies 240 Type I extremizer pairs (218 exceeding single-layer depth t + 6) and shows that no non-multiplicity Type II extremizer pair with t ≥ 4 exists below g_(F) = 21 = g_(F)(N_(4, 1)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_non-multiplicity-type-ii-extremizers-e.pdf](Jung_2026_non-multiplicity-type-ii-extremizers-e.pdf) | 162,071 | `049846dbc98c722058ed31fa345aa926323251e91fbcc4b0ef0820bd86b31419` | [Zenodo](https://zenodo.org/records/25481837/files/Jung_2026_non-multiplicity-type-ii-extremizers-e.pdf?download=1) |
| non-multiplicity-type-ii-extremizers-e-reproduction-1.0.1.zip | 214,902 | `0bbd0d1d2a466495a6ccb4f0d3820a3eee649213735bd4fb7420bfe5aeacd0f9` | [Zenodo](https://zenodo.org/records/25481837/files/non-multiplicity-type-ii-extremizers-e-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_nonmultextrem.py`, `verify_nonmultextrem.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonmultextrem.py` (-ISB, -ISBO): `ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25481837](https://doi.org/10.5281/zenodo.25481837) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467388](https://doi.org/10.5281/zenodo.25467388) |

## Cite

```bibtex
@misc{jung25467387,
  author = {Jung, Henry Chan},
  title = {Non-Multiplicity Type II Extremizers (e = 2t - 1) and Multi-Layer Type I Depth Divergence (e = t + 2) on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25481837}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
