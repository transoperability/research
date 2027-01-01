# Unconditional One-Third Height-2 Ceiling for Numerical Semigroup Apéry Drop Excess

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-30 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25792087](https://doi.org/10.5281/zenodo.25792087) · [All versions: 10.5281/zenodo.25472791](https://doi.org/10.5281/zenodo.25472791) · [Zenodo record](https://zenodo.org/records/25792087)

**Keywords:** numerical semigroups, Ap\'ery drop, Cohen-Macaulay type, Sidon sets, height-2 Ap\'ery sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S with embedding dimension e(S), Cohen–Macaulay type t(S), and Apéry drop d_(m)(S) = m − max_(c ∈ ℤ)|{(x, y) ∈ Ap (S, m)²: x + y = c}| relative to a nonzero element m ∈ S, recent work broke the quarter-quadratic barrier by constructing Sidon-interval hybrid Apéry sets achieving liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3 and proving a 1/3 height-2 ceiling under the assumption that R₂ is reflection-symmetric about the shifted sum-center σ/2. Three sharp questions remained open: whether the exact integer ceiling ⌊(d² − 4d + 1)/3⌋ holds without any symmetry or matched-set hypothesis on R₂, whether every integer d ≥ 4 (including d ≡ 0 (mod 3)) attains this ceiling, and whether positive non-multiplicity excess holds at d = 7. We resolve all three questions. First, under the three standing hypotheses of a height-2 multiplicity Apéry set, m > 2d, and a (2, 2)-dominant sum-center C^(*) = 4m + σ, we prove the unconditional universal 1/3 height-2 ceiling (removing all symmetry and matched-set hypotheses on R₂): for every such Apéry set with Apéry drop d ≥ 2, the matched set M = R₂ ∩ (σ − R₂) automatically forces its complement U = {1, …, m − 1} M to split into an edge block and a reflection-symmetric core in both the upward-shift (σ = m + h) and downward-shift (σ = m − h) regimes, yielding |(R₁ + R₁) ∩ R₂| ≤ (d² − d + 1)/3. Tracking the active height-1 set R₁^(act) = {r ∈ R₁: ∃ r^(′) ∈ R₁ with r + r^(′) ∈ R₂} simultaneously excludes every m + r (r ∈ R₁^(act)) from PF (S) + m and upgrades the excess ceiling to t(S) − e(S) ≤ ⌊(d² − 4d + 1)/3⌋ unconditionally, with zero symmetry assumption on R₂ and without requiring R₂ = M or t(S) = |R₂|. Second, by adjoining the self-reflected midpoint μ_(mid) = σ/2 to the Sidon-interval hybrid, we construct midpoint-augmented hybrids ℋ_(h, q)^(*)(K) achieving t(S) − e(S) = ⌊(d² − 4d + 1)/3⌋ at every d = 3s ≥ 6 with exact runner-up gap Δ = 2q + 2, while proving via an all-centers bound that the even-core family ℋ_(h, q)^(even)(K) alone attains the ceiling for every d ≥ 4 with exact gap Δ = 2q + 1 (at (h, q) = (s + 1, s − 1), (s, s), (s + 1, s) for d = 3s, 3s + 1, 3s + 2), which together with explicit witnesses at d = 2, 3 establishes exact integer optimality across the entire height-2 class of for every d ≥ 2 (and at every d ≥ 7 forces Case A with R₁^(act) = U and (h, k) confined to at most two pairs—and the single pair (s + 1, 2s) when d = 3s + 2). Third, setting q = 0 and adjoining μ = m − 1 < m yields the midpoint-only non-multiplicity family ℋ_(h, 0)^(*, nm)(K) with d_(m) = 5 + h, t − e = h − 1, and exact gap Δ = 1 (proved across all centers), giving an explicit hand-checkable d = 7 witness (m = 22, μ = 21, e = 15, t = 16, t − e = 1 > 0) and extending the explicit family-based range for positive non-multiplicity excess T_(max)^(non-mult)(d) > 0 to all d ≥ 7; sporadic examples in Section 6 also realize t > e at every d ∈ {3, 4, 5, 6}, giving T_(max)^(non-mult)(d) > 0 for all d ≥ 3 (while the super-linear threshold t − e > d − 2 remains d ≥ 9). The finite instances and algebraic inequalities listed in Section 5 are checked by a standalone zero-dependency exact integer and rational Python verifier.

Open question. Height ≥ 3 and the global quadratic constant: Theorem (in the paper) proves that ⌊(d² − 4d + 1)/3⌋ is the exact unconditional ceiling for height-2 multiplicity Apéry sets with (2, 2)-dominant centers and m > 2d. Can height-3 or higher-height Apéry sets break the 1/3 quadratic barrier, or does limsup_(d → ∞)T_(max)(d)/d² = 1/3 hold unconditionally across all numerical semigroups?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unconditional-1-3-height-2-ceiling.pdf |  | `9a2a833be8033f61db05cee49c82ecba2f914370fd6896246912504f2943837f` | [Zenodo](https://zenodo.org/records/25792087/files/Jung_2026_unconditional-1-3-height-2-ceiling.pdf?download=1) |
| unconditional-1-3-height-2-ceiling-reproduction-1.0.9.zip |  | `5e6aa8dbb8b8a0b997bdc3746c0d7cec4c5edf0e4bde16cc4e2ee8b30ea64e51` | [Zenodo](https://zenodo.org/records/25792087/files/unconditional-1-3-height-2-ceiling-reproduction-1.0.9.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_univonethird.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_univonethird.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25792087](https://doi.org/10.5281/zenodo.25792087) |
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25787481](https://doi.org/10.5281/zenodo.25787481) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25780004](https://doi.org/10.5281/zenodo.25780004) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25776201](https://doi.org/10.5281/zenodo.25776201) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25773774](https://doi.org/10.5281/zenodo.25773774) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25650162](https://doi.org/10.5281/zenodo.25650162) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25615304](https://doi.org/10.5281/zenodo.25615304) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547492](https://doi.org/10.5281/zenodo.25547492) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25513291](https://doi.org/10.5281/zenodo.25513291) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472792](https://doi.org/10.5281/zenodo.25472792) |

## Cite

```bibtex
@misc{jung25472791,
  author = {Jung, Henry Chan},
  title = {Unconditional One-Third Height-2 Ceiling for Numerical Semigroup Apéry Drop Excess},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25792087}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
