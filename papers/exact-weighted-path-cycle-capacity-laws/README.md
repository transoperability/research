# Exact Weighted Path and Cycle Capacity Laws and Single-Bridge Invariance in Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25668756](https://doi.org/10.5281/zenodo.25668756) · [All versions: 10.5281/zenodo.25641898](https://doi.org/10.5281/zenodo.25641898) · [Zenodo record](https://zenodo.org/records/25668756)

**Keywords:** graph burning, weighted graph burning, paths, cycles, capacity law, single-bridge invariance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the weighted burning number b_(w)(G) of paths and cycles with positive integer edge weights. For uniform weight W, the capacity criterion for paths P_(n)(W) (n ≥ 1) and cycles C_(n)(W) (n ≥ 3) is due to Abdoli Masinan et al. in the equivalent vertex-delay model; we record its exact closed form b_(w)(P_(n)(W)) = b_(w)(C_(n)(W)) = min {L ≥ 1: M_(W)(L) ≥ n}, where M_(W)(L) = L + Wq(q − 1) + 2qs = Wq² + (2q + 1)s (q = ⌊L/W⌋, s = L − qW) is the L-round weighted coverage capacity (the second form appears in the proof of Theorem B.2 of Abdoli Masinan et al.), interpolating between b_w=⌈√(n)⌉ (W = 1) and linear saturation b_(w) = n (n ≤ W), and yielding the explicit interval √(Wn)-W < b_w(P_n(W))=b_w(C_n(W)) ≤ ⌈√(Wn)⌉. We also prove Single-Bridge Cycle Invariance: for every n ≥ 3 and every integer weight W^(*) ≥ 1, the cycle C_(n)^(*)(W^(*)) consisting of n − 1 unit-weight edges and a single bridge of weight W^(*) satisfies b_w(C_n^*(W^*))=⌈√(n)⌉, completely invariant to W^(*), and we note that invariance already fails for two heavy edges. Pure-integer dual-solver verification confirms all identities, explicit bounds, and boundary cases across 561 exact checks.

Open question. Characterizing weighted burning number invariance and threshold shifts for cycles C_(n) with k ≥ 2 heavy bridges of weights W₁^(*), …, W_(k)^(*) ≥ 2 remains open. Invariance already fails for k = 2: in C₄ with opposite edges of weight W ≥ 2, b_w=3>⌈√(4)⌉=2, since a radius-1 ball reaches at most two vertices and a radius-0 ball one. Exact verification also confirms failure at n = 9 when two edges of weight 2 at positions 0 and 2 isolate a segment of length 2 (b_(w) = 4 > 3); characterizing the …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-weighted-path-cycle-capacity-laws-reproduction-1.0.1.zip |  | `8e493a750ece4ecddc507177833782a8eab8b4da45eb1a7789f9a98e3c60a86c` | [Zenodo](https://zenodo.org/records/25668756/files/exact-weighted-path-cycle-capacity-laws-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-weighted-path-cycle-capacity-laws.pdf |  | `4d1be67e6c738a5548e63ac05120ed1162b1082a1d48fb61acd2477f3fc48cc9` | [Zenodo](https://zenodo.org/records/25668756/files/Jung_2026_exact-weighted-path-cycle-capacity-laws.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `main.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `AST_7ZERO=(0, 0, 0, 0, 0, 0, 0) CHECKS=561 NEGCTRL=1 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668756](https://doi.org/10.5281/zenodo.25668756) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641899](https://doi.org/10.5281/zenodo.25641899) |

## Cite

```bibtex
@misc{jung25641898,
  author = {Jung, Henry Chan},
  title = {Exact Weighted Path and Cycle Capacity Laws and Single-Bridge Invariance in Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668756}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
