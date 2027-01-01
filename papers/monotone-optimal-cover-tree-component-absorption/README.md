# Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25625568](https://doi.org/10.5281/zenodo.25625568) · [All versions: 10.5281/zenodo.25625567](https://doi.org/10.5281/zenodo.25625567) · [Zenodo record](https://zenodo.org/records/25625568)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, tree path cover, hub merging, fixed-point operator

## Abstract

Linear and cyclic optimal-cover bounds (SELF-25064290-H11, H12) require residual components outside the staggered star centers and spine set S to be paths or cycles, forcing any branching vertex h of a residual tree T_(i) into S and severing its incident branches into separate path components. We introduce monotone optimal-cover tree-component absorption (SELF-25064290-H13), defining C_(i)^(tree)(τ) as the minimum sum ∑_r=1^k ⌈√(L(Q_r))⌉ over all families of pairwise vertex-disjoint simple paths Q₁, …, Q_(k) in T_(i) covering the unburned subset U_(i)(τ) = {v ∈ V(T_(i)): d_(π)(v) > τ}. When an absorbed branching hub h ∈ T_(i) (d_(π)(h) ≤ τ) has multiple unburned legs, C_(i)^(tree)(τ) allows two legs to merge through h into a single path whenever ⌈√(w(L_1) + w(h) + w(L_2))⌉ < ⌈√(w(L_1))⌉ + ⌈√(w(L_2))⌉, avoiding spine-cut penalties. We prove monotonicity of the residual operator M_(π)(τ), pointwise dominance M_(π)(τ) ≤ H_(π)(τ) over any fixed path decomposition, and soundness b_(w)(G) ≤ c_(r) + τ_(H13)^(*). Pure-integer dual-mode verification (15/15 checks, DIFF=0) establishes strict separation b_(w)(G) < b_(H13) < b_(H11) (e.g., 5 < 7 < 8).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_monotone-optimal-cover-tree-component-absorption.pdf](Jung_2026_monotone-optimal-cover-tree-component-absorption.pdf) | 99,081 | `08bc63d9f76975818aca304581c0a469b0418c7aa628ab9c6cd92edf354f0c04` | [Zenodo](https://zenodo.org/records/25625568/files/Jung_2026_monotone-optimal-cover-tree-component-absorption.pdf?download=1) |
| monotone-optimal-cover-tree-component-absorption-reproduction-1.0.0.zip | 105,512 | `416a76e238b7f8e1420a4f4cb3ab609d6e4ea5f4f674a1b7618eb0f71295469e` | [Zenodo](https://zenodo.org/records/25625568/files/monotone-optimal-cover-tree-component-absorption-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 large=3 neg=2 total=15`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625568](https://doi.org/10.5281/zenodo.25625568) |

## Cite

```bibtex
@misc{jung25625567,
  author = {Jung, Henry Chan},
  title = {Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625568}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
