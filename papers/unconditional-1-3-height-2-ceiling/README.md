# The Unconditional 1/3 Height-2 Ceiling, All-d Exact Integer Optimality via Midpoint-Augmented Sidon-Interval Hybrids, and Positive Non-Multiplicity Excess for All d >= 7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25650162](https://doi.org/10.5281/zenodo.25650162) · [All versions: 10.5281/zenodo.25472791](https://doi.org/10.5281/zenodo.25472791) · [Zenodo record](https://zenodo.org/records/25650162)

**Keywords:** numerical semigroups, Apery drop, Cohen-Macaulay type, Sidon sets, height-2 Apery sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S with embedding dimension e(S), Cohen–Macaulay type t(S), and Apéry drop d_(m)(S) = m − max_(c ∈ ℤ)|{(x, y) ∈ Ap (S, m)²: x + y = c}| relative to a nonzero element m ∈ S, recent work broke the quarter-quadratic barrier by constructing Sidon-interval hybrid Apéry sets achieving liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3 and proving a 1/3 height-2 ceiling under the assumption that R₂ is reflection-symmetric about the shifted sum-center σ/2. Three sharp questions remained open: whether the 1/3 ceiling holds without any symmetry hypothesis on R₂, whether every integer d ≥ 4 (including d ≡ 0 (mod 3)) attains the exact integer ceiling ⌊(d² − 4d + 1)/3⌋, and whether positive non-multiplicity excess holds at d = 7. We resolve all three questions. First, we prove the unconditional universal 1/3 height-2 ceiling: for every height-2 multiplicity Apéry set with m > 2d whose Apéry drop d ≥ 2 is attained at a (2, 2)-dominant center C^(*) = 4m + σ, the matched set M = R₂ ∩ (σ − R₂) automatically forces its complement U = {1, …, m − 1} M to split into an edge block and a reflection-symmetric core in both the upward-shift (σ = m + h) and downward-shift (σ = m − h) regimes, yielding |(R₁ + R₁) ∩ R₂| ≤ (d² − d + 1)/3 and t(S) − e(S) ≤ (d² − d − 2)/3 with zero symmetry assumption on R₂ (and t(S) − e(S) ≤ ⌊(d² − 4d + 1)/3⌋ whenever R₂ = M and t(S) = |R₂|). Second, by adjoining the self-reflected midpoint μ_(mid) = σ/2 to the Sidon-interval hybrid, we construct midpoint-augmented hybrids ℋ_(h, q)^(*)(K) achieving t(S) − e(S) = ⌊(d² − 4d + 1)/3⌋ at every d = 3s ≥ 6 with exact runner-up gap Δ = 2q + 2 (and prove via an all-centers bound that the even-core realization ℋ_(s + 1, s − 1)^(even)(K) attains the same ceiling with exact gap Δ = 2q + 1), completing exact integer optimality, within the height-2 class with R₂ = M and t(S) = |R₂| of(2), for every d ≥ 4 (the unconditional height-2 bound of part (1) is the larger (d² − d − 2)/3). Third, setting q = 0 and adjoining μ = m − 1 < m yields the midpoint-only non-multiplicity family ℋ_(h, 0)^(*, nm)(K) with d_(m) = 5 + h, t − e = h − 1, and exact gap Δ = 1 (proved across all centers), giving an explicit hand-checkable d = 7 witness (m = 22, μ = 21, e = 15, t = 16, t − e = 1 > 0) and extending the explicit family-based range for positive non-multiplicity excess T_(max)^(non-mult)(d) > 0 to all d ≥ 7; sporadic examples in Section 6 also realize t > e at every d ∈ {3, 4, 5, 6}, giving T_(max)^(non-mult)(d) > 0 for all d ≥ 3 (while the super-linear threshold t − e > d − 2 remains d ≥ 9). The finite instances and algebraic inequalities listed in Section 5 are checked by a standalone zero-dependency exact integer and rational Python verifier.

Open question. Height ≥ 3 and the global quadratic constant: Theorem (in the paper) proves that 1/3 is the exact unconditional ceiling for height-2 multiplicity Apéry sets with (2, 2)-dominant centers. Can height-3 or higher-height Apéry sets break the 1/3 quadratic barrier, or does limsup_(d → ∞)T_(max)(d)/d² = 1/3 hold unconditionally across all numerical semigroups?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unconditional-1-3-height-2-ceiling.pdf](Jung_2026_unconditional-1-3-height-2-ceiling.pdf) | 192,501 | `d7bb67bdae4ddffab8c72d44b74d713c40ba53bcb816cfba5cb2e7046d95a668` | [Zenodo](https://zenodo.org/records/25650162/files/Jung_2026_unconditional-1-3-height-2-ceiling.pdf?download=1) |
| unconditional-1-3-height-2-ceiling-reproduction-1.0.4.zip | 242,751 | `25af8f1b1f64fd5a2e8534dd9673e9ef643c7e263d171239539ee1e4ff56b87d` | [Zenodo](https://zenodo.org/records/25650162/files/unconditional-1-3-height-2-ceiling-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_univonethird.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_univonethird.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25650162](https://doi.org/10.5281/zenodo.25650162) |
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
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650162}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
