# Figure-Eight Two-Cycle Graphs Always Admit Nonempty Strict Cores under Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25313952](https://doi.org/10.5281/zenodo.25313952) · [All versions: 10.5281/zenodo.25313951](https://doi.org/10.5281/zenodo.25313951) · [Zenodo record](https://zenodo.org/records/25313952)

**Keywords:** altruistic hedonic games, strict core, average equal treatment, figure-eight graphs, friendship graphs, figure-eight graph, cut-vertex identification, negative control $C_9$/$C_{10}$, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under the average equal-treatment altruistic hedonic game (avg-EQ) on friendship graphs, pure cycles C_(m) have an empty strict core if and only if m ∈ {9, 10} and an empty ordinary core if and only if m = 10. While joining two cycles C_(p) and C_(q) by a bridge edge requires a three-regime construction to seal the bridge, we prove that identifying a single cut-vertex w between any two cycles C_(p) and C_(q) (3 ≤ p ≤ q) yields a figure-eight graph F_(p, q) = C_(p) ⋅ C_(q) (N = p + q − 1 vertices) that admits a nonempty strict core in avg-EQ via a single unified partition Π_(p, q) = {N[w]} ∪ 𝒫(P_(p − 3)) ∪ 𝒫(P_(q − 3)) for every pair p, q ≥ 3 (including C₉ ⋅ C₉, C₉ ⋅ C₁₀, and C₁₀ ⋅ C₁₀). Here N[w] is the 5-vertex closed neighborhood of the degree-4 cut-vertex w (inducing K_(1, 4) for p, q ≥ 4, and a triangle with two pendant leaves for p = 3, q ≥ 4, while Π_(3, 3) = {V(F_(3, 3))}), which is algebraically sealed against every intersecting coalition, reducing stability to disjoint path decompositions of P_(p − 3) and P_(q − 3). Exhaustive checks over all 2^(N) − 1 coalitions for all 25 figure-eight graphs with p + q ≤ 14 (N ≤ 13) and structural verification for all 105 pairs with 3 ≤ p ≤ q ≤ 16 confirm the theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_figure-eight-two-cycle-graphs-always.pdf](Jung_2026_figure-eight-two-cycle-graphs-always.pdf) | 88,042 | `c205563366f610bbc0d0fd3eaae5bbf29488bb7cebc3461d394edb424924c577` | [Zenodo](https://zenodo.org/records/25313952/files/Jung_2026_figure-eight-two-cycle-graphs-always.pdf?download=1) |
| figure-eight-two-cycle-graphs-always-reproduction-1.0.0.zip | 96,329 | `7c1f12beab0917a01d0c0a4172fc5b1373f8a542be0e960ae509e32b0222d4c0` | [Zenodo](https://zenodo.org/records/25313952/files/figure-eight-two-cycle-graphs-always-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_figure8_cycles_avg_eq.py` (-ISB, -ISBO): `exhaustive=25 canonical_3_to_16=105 alg_checks=488 negative_controls=2/2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313952](https://doi.org/10.5281/zenodo.25313952) |

## Cite

```bibtex
@misc{jung25313951,
  author = {Jung, Henry Chan},
  title = {Figure-Eight Two-Cycle Graphs Always Admit Nonempty Strict Cores under Average Equal Treatment},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25313952}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
