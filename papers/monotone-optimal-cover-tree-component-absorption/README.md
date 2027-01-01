# Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25725748](https://doi.org/10.5281/zenodo.25725748) · [All versions: 10.5281/zenodo.25625567](https://doi.org/10.5281/zenodo.25625567) · [Zenodo record](https://zenodo.org/records/25725748)

**Keywords:** weighted graph burning, tree path cover, hub merging, fixed-point operator, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Linear optimal-cover bounds for vertex-weighted graph burning require residual components outside the staggered star centers and spine set S to be paths, so a branching residual tree T_(i) must be broken up before those bounds apply, for instance by placing its hub h in S (the baseline compared against here) or by placing all but two of its legs in S. We introduce monotone optimal-cover tree-component absorption, defining C_(i)^(tree)(τ) as the minimum sum ∑_r=1^k ⌈√(L(Q_r))⌉ over all families of pairwise vertex-disjoint simple paths Q₁, …, Q_(k) in T_(i) covering the unburned subset U_(i)(τ) = {v ∈ V(T_(i)): d_(π)(v) > τ}. When an absorbed branching hub h ∈ V(T_(i)) (d_(π)(h) ≤ τ) has multiple unburned legs (single-vertex or path legs), C_(i)^(tree)(τ) allows two legs L₁, L₂ with total weights w(L₁), w(L₂) to merge through h into a single path whenever ⌈√(w(L_1) + w(h) + w(L_2))⌉ < ⌈√(w(L_1))⌉ + ⌈√(w(L_2))⌉, avoiding spine-cut penalties. We prove monotonicity of the residual operator M_(π)(τ), pointwise dominance M_(π)(τ) ≤ H_(π)(τ; 𝒟) for all τ ≥ ρ_(π) over any fixed path decomposition 𝒟 whose cut vertices satisfy d_(π)(h) ≤ ρ_(π), and soundness b_(w)(G) ≤ c_(r) + τ_(tree)^(*) conditioned on the weighted-path lemma in radius form (known for uniform weights and confirmed by the packaged exhaustive checker verification/verify.py --path-lemma 25 for all positive-integer compositions of total weight W ≤ 25, making the bound unconditional on all five witnesses). We also exhibit an infinite family at the ρ_(π)-absorption boundary where, against the fixed decomposition S = {h}, b_path - b_tree = 2t - ⌈√(2t^2 + 3t)⌉ ∼ (2 - √(2)) t → ∞ (other spine sets can do better: placing all three legs in S gives the bound 5). Pure-integer dual-mode verification (162/162 checks: thm1=5, large=3, conn=5, neg=3, dp=40, rand_dp=100, gap_fam=6; gap=5 reported separately; DIFF=0) confirms strict separation b_(w)(G) < b_(tree) < b_(path) (e.g., 5 < 7 < 8) on five connected spider-tree witnesses.

Open question. Does the weighted-path lemma in radius form hold at total weight W = 36 and beyond, or is there a smallest non-uniform counterexample? A general proof would make Theorem (in the paper) unconditional across all positive-integer vertex weights.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_monotone-optimal-cover-tree-component-absorption.pdf |  | `04eb9c28348b26e859a06dc7d906052970b7098ece10fdab4055108805d2ebf8` | [Zenodo](https://zenodo.org/records/25725748/files/Jung_2026_monotone-optimal-cover-tree-component-absorption.pdf?download=1) |
| monotone-optimal-cover-tree-component-absorption-reproduction-1.0.5.zip |  | `05df3b62c66d3598ac113c357b9ce441a8ac0c06d0fca6f8c7e1b0fa9be2283c` | [Zenodo](https://zenodo.org/records/25725748/files/monotone-optimal-cover-tree-component-absorption-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 large=3 conn=5 neg=3 dp=40 rand_dp=100 gap_fam=6 total=162`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25725748](https://doi.org/10.5281/zenodo.25725748) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25698243](https://doi.org/10.5281/zenodo.25698243) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25687777](https://doi.org/10.5281/zenodo.25687777) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673979](https://doi.org/10.5281/zenodo.25673979) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25663979](https://doi.org/10.5281/zenodo.25663979) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625568](https://doi.org/10.5281/zenodo.25625568) |

## Cite

```bibtex
@misc{jung25625567,
  author = {Jung, Henry Chan},
  title = {Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725748}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
