# Exact Weighted Path and Cycle Capacity Laws and Single-Bridge Invariance in Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25641899](https://doi.org/10.5281/zenodo.25641899) · [All versions: 10.5281/zenodo.25641898](https://doi.org/10.5281/zenodo.25641898) · [Zenodo record](https://zenodo.org/records/25641899)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact weighted path, cycle capacity laws, single-bridge invariance

## Abstract

We study the weighted burning number b_(w)(G) of paths and cycles with positive integer edge weights. For uniform weight W, the capacity criterion for paths P_(n)(W) (n ≥ 1) and cycles C_(n)(W) (n ≥ 3) is due to Abdoli Masinan et al. in the equivalent vertex-delay model; we record its exact closed form b_(w)(P_(n)(W)) = b_(w)(C_(n)(W)) = min {L ≥ 1: M_(W)(L) ≥ n}, where M_(W)(L) = L + Wq(q − 1) + 2qs (q = ⌊L/W⌋, s = L − qW) is the L-round weighted coverage capacity, interpolating between b_w=⌈√(n)⌉ (W = 1) and linear saturation b_(w) = n (n ≤ W). We also prove Single-Bridge Cycle Invariance: for every n ≥ 3 and every integer weight W^(*) ≥ 1, the cycle C_(n)^(*)(W^(*)) consisting of n − 1 unit-weight edges and a single bridge of weight W^(*) satisfies b_w(C_n^*(W^*))=⌈√(n)⌉, completely invariant to W^(*). Pure-integer dual-solver verification confirms all identities across 579 exact checks.

Open question. Characterizing weighted burning number invariance and threshold shifts for cycles C_(n) with k ≥ 2 heavy bridges of weights W₁^(*), …, W_(k)^(*) ≥ 2 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-weighted-path-cycle-capacity-laws-reproduction-1.0.0.zip | 81,868 | `2b1b25d5943ee34fa223a8609e8c6e3287619f192cea25a9bd2ae78a63368f00` | [Zenodo](https://zenodo.org/records/25641899/files/exact-weighted-path-cycle-capacity-laws-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-weighted-path-cycle-capacity-laws.pdf](Jung_2026_exact-weighted-path-cycle-capacity-laws.pdf) | 79,697 | `17392785492d98b87a6160870ffb2e020fd8275cb1e17da183a5ae18d1398110` | [Zenodo](https://zenodo.org/records/25641899/files/Jung_2026_exact-weighted-path-cycle-capacity-laws.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `main.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `AST_7ZERO=(0, 0, 0, 0, 0, 0, 0) CHECKS=579 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641899](https://doi.org/10.5281/zenodo.25641899) |

## Cite

```bibtex
@misc{jung25641898,
  author = {Jung, Henry Chan},
  title = {Exact Weighted Path and Cycle Capacity Laws and Single-Bridge Invariance in Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641899}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
