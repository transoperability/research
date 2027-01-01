# Weighted Edge Contraction in Graph Burning: The Universal (0,+1) Stability Theorem

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25645323](https://doi.org/10.5281/zenodo.25645323) · [All versions: 10.5281/zenodo.25644104](https://doi.org/10.5281/zenodo.25644104) · [Zenodo record](https://zenodo.org/records/25645323)

**Keywords:** graph burning, weighted graph burning, edge contraction, edge addition, stability, horizon shift, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact behavior of the edge-weighted burning number b_(w)(G) under single-edge contraction, multi-edge contraction, and edge addition. Whereas subdividing a single edge of weight W can inflate the unweighted burning number to ⌈√(W+1)⌉→∞ while b_(w)(G) = 2, we prove that contracting an edge e = {u, v} of arbitrary positive integer weight w(e) ≥ 1 satisfies the universal stability law b_(w)(G/e) ≤ b_(w)(G) ≤ b_(w)(G/e) + 1. The proof rests on a one-sided casualty dichotomy: in any optimal schedule for G/e avoiding the contracted vertex z, casualties leaving z at u and those leaving at v cannot coexist, so prepending a single source at round 1 covers all of them in L + 1 rounds. Because the argument never uses adjacency of u and v, it immediately yields the edge-addition stability corollary b_(w)(H + e^(*)) ≤ b_(w)(H) ≤ b_(w)(H + e^(*)) + 1 and a (+1, +1) shift law for anchor-based re-anchoring budgets and horizons. We prove tightness for every L ≥ 2 and W ≥ L via an explicit connected family G_(L, W) with pendant weight 2L, prove equality b_(w)(G/e) = b_(w)(G) on stars with m ≥ 2 leaves of weight W ≤ m − 1, and verify all claims and explicit counterexample controls computationally.

Open question. Multi-edge exact sharpness. For a set F of k ≥ 2 edges, which weighted graphs achieve the full additive gap b_(w)(G) = b_(w)(G/F) + |F|?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-edge-contraction-graph-burning-universal-reproduction-1.0.1.zip |  | `820e2227874cc5753e73979d099e1ad77d5e7f39e8110ff139b1cd68e0f81e2e` | [Zenodo](https://zenodo.org/records/25645323/files/weighted-edge-contraction-graph-burning-universal-reproduction-1.0.1.zip?download=1) |
| Jung_2026_weighted-edge-contraction-graph-burning-universal.pdf |  | `6c61e4d733b95c331e07991114daf7255ec8159313c214b70423eb6c6ecedbb2` | [Zenodo](https://zenodo.org/records/25645323/files/Jung_2026_weighted-edge-contraction-graph-burning-universal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CHECKS=726 FAILURES=0 LIFT_SUCCESS=250/250`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25645323](https://doi.org/10.5281/zenodo.25645323) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25644105](https://doi.org/10.5281/zenodo.25644105) |

## Cite

```bibtex
@misc{jung25644104,
  author = {Jung, Henry Chan},
  title = {Weighted Edge Contraction in Graph Burning: The Universal (0,+1) Stability Theorem},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25645323}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
