# Weighted Graph Joins in Graph Burning: Complete-Bipartite Collapse, Crossing Barriers, and Exact Trichotomy

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25650634](https://doi.org/10.5281/zenodo.25650634) · [All versions: 10.5281/zenodo.25650633](https://doi.org/10.5281/zenodo.25650633) · [Zenodo record](https://zenodo.org/records/25650634)

**Keywords:** weighted graph burning, graph join, complete bipartite bridge, crossing barrier, trichotomy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact weighted burning number b_(w)(G₁+_(W)G₂) of the weighted join of any two finite weighted graphs G₁, G₂ connected by a complete bipartite bridge of uniform positive integer weight W. First, we prove the universal two-seed collapse b_(w)(G₁+_(W)G₂) ≤ W + 2, independent of the orders, diameters, or internal weights of G₁ and G₂. Second, we establish a crossing-barrier lemma showing that whenever b ≤ W + 1, no shortest path of length at most b − 1 can traverse the bridge twice, and whenever b ≤ W, no path can traverse it even once. This yields an exact three-regime trichotomy expressing b_(w)(G₁+_(W)G₂) solely in terms of W, min (b_(w)(G₁), b_(w)(G₂)), and the disjoint-union burning number b_(w)(G₁ ⊔ G₂). As immediate consequences, we recover the known closed-form formula for weighted complete bipartite graphs K_(n₁, n₂)(W), prove unbounded join collapse b_(w)(G₁ ⊔ G₂) − b_(w)(G₁+_(W)G₂) → ∞, and characterize the three-phase transition as W varies. All results are verified across 384 finite instances by a pure-integer dual-solver audit.

Open question. For a t-part weighted join G₁+_(W)⋯+_(W)G_(t) (t ≥ 3) with arbitrary internal graphs G_(j) and distinct inter-part weights W_(ij), what is the exact generalization of the trichotomy in Theorem (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-graph-joins-graph-burning-complete-reproduction-1.0.0.zip |  | `137500a17093cdbe026db9809955096a9860ab929f9d4a9ffe0ac170488b67ad` | [Zenodo](https://zenodo.org/records/25650634/files/weighted-graph-joins-graph-burning-complete-reproduction-1.0.0.zip?download=1) |
| Jung_2026_weighted-graph-joins-graph-burning-complete.pdf |  | `1724aecee6371a0d8fc8c167b1b8bcc8ccd91a6c64006f0e076a7aa293a5568c` | [Zenodo](https://zenodo.org/records/25650634/files/Jung_2026_weighted-graph-joins-graph-burning-complete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25650634](https://doi.org/10.5281/zenodo.25650634) |

## Cite

```bibtex
@misc{jung25650633,
  author = {Jung, Henry Chan},
  title = {Weighted Graph Joins in Graph Burning: Complete-Bipartite Collapse, Crossing Barriers, and Exact Trichotomy},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650634}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
