# The Unconditional 1/3 Height-2 Ceiling, All-d Exact Integer Optimality via Midpoint-Augmented Sidon-Interval Hybrids, and Positive Non-Multiplicity Excess for All d >= 7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25615304](https://doi.org/10.5281/zenodo.25615304) · [All versions: 10.5281/zenodo.25472791](https://doi.org/10.5281/zenodo.25472791) · [Zenodo record](https://zenodo.org/records/25615304)

**Keywords:** numerical semigroups, Apery drop, B2AGI, Transoperability, Theory of Transoperability, ToT, unconditional 1/3 height-2 ceiling

## Abstract

For a numerical semigroup S with embedding dimension e(S), Cohen–Macaulay type t(S), and Apéry drop d_(m)(S) = m − max_(c ∈ ℤ)|{(x, y) ∈ Ap (S, m)²: x + y = c}| relative to a nonzero element m ∈ S, recent work broke the quarter-quadratic barrier by constructing Sidon-interval hybrid Apéry sets achieving liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3 and proving a 1/3 height-2 ceiling under the assumption that R₂ is reflection-symmetric about the shifted sum-center σ/2. Three sharp questions remained open: whether the 1/3 ceiling holds without any symmetry hypothesis on R₂, whether every integer d ≥ 4 (including d ≡ 0 (mod 3)) attains the exact integer ceiling ⌊(d² − 4d + 1)/3⌋, and whether positive non-multiplicity excess holds at d = 7. We resolve all three questions. First, we prove the unconditional universal 1/3 height-2 ceiling: for every height-2 multiplicity Apéry set with m > 2d whose Apéry drop d ≥ 2 is attained at a (2, 2)-dominant center C^(*) = 4m + σ, the matched set M = R₂ ∩ (σ − R₂) automatically forces its complement U = {1, …, m − 1} M to split into an edge block and a reflection-symmetric core in both the upward-shift (σ = m + h) and downward-shift (σ = m − h) regimes, yielding |(R₁ + R₁) ∩ R₂| ≤ (d² − d + 1)/3 and t(S) − e(S) ≤ (d² − d − 2)/3 with zero symmetry assumption on R₂ (and t(S) − e(S) ≤ ⌊(d² − 4d + 1)/3⌋ whenever R₂ = M and t(S) = |R₂|). Second, by adjoining the self-reflected midpoint μ_(mid) = σ/2 to the Sidon-interval hybrid, we construct midpoint-augmented hybrids ℋ_(h, q)^(*)(K) achieving t(S) − e(S) = ⌊(d² − 4d + 1)/3⌋ at every d = 3s ≥ 6 with exact runner-up gap Δ = 2q + 2, completing all-d exact integer optimality for every d ≥ 4. Third, setting q = 0 and adjoining μ = m − 1 < m yields the midpoint-only non-multiplicity family ℋ_(h, 0)^(*, nm)(K) with d_(m) = 5 + h, t − e = h − 1, and exact gap Δ = 1, giving an explicit hand-checkable d = 7 witness (m = 22, μ = 21, e = 15, t = 16, t − e = 1 > 0) and extending the explicit family-based range for positive non-multiplicity excess T_(max)^(non-mult)(d) > 0 to all d ≥ 7; sporadic examples in Section 6 also realize t > e at every d ∈ {3, 4, 5, 6}, giving T_(max)^(non-mult)(d) > 0 for all d ≥ 3 (while the super-linear threshold t − e > d − 2 remains d ≥ 9). All algebraic bounds, finite-witness invariants, exact O(m²) drop and gap counts, and all-K fixed-drop lifting are certified by a standalone zero-dependency exact integer and rational Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unconditional-1-3-height-2-ceiling.pdf](Jung_2026_unconditional-1-3-height-2-ceiling.pdf) | 163,470 | `ea42952f79db78ddc5a993885d33027ca1fa3dc9610ec7aae27e55b3ab3c643a` | [Zenodo](https://zenodo.org/records/25615304/files/Jung_2026_unconditional-1-3-height-2-ceiling.pdf?download=1) |
| unconditional-1-3-height-2-ceiling-reproduction-1.0.3.zip | 209,052 | `9809c33656d50036d9dca8dc77b0ad643fb5b740e9cea2f883dc47f407717f86` | [Zenodo](https://zenodo.org/records/25615304/files/unconditional-1-3-height-2-ceiling-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_univonethird.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_univonethird.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25615304](https://doi.org/10.5281/zenodo.25615304) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547492](https://doi.org/10.5281/zenodo.25547492) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25513291](https://doi.org/10.5281/zenodo.25513291) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472792](https://doi.org/10.5281/zenodo.25472792) |

## Cite

```bibtex
@misc{jung25472791,
  author = {Jung, Henry Chan},
  title = {The Unconditional 1/3 Height-2 Ceiling, All-d Exact Integer Optimality via Midpoint-Augmented Sidon-Interval Hybrids, and Positive Non-Multiplicity Excess for All d >= 7},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615304}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
