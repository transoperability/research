# Weighted Edge Subdivision vs. Metric Weighting in Graph Burning: Bidirectional Separation and the 2b - 1 Lifting Theorem

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25675051](https://doi.org/10.5281/zenodo.25675051) · [All versions: 10.5281/zenodo.25651915](https://doi.org/10.5281/zenodo.25651915) · [Zenodo record](https://zenodo.org/records/25675051)

**Keywords:** weighted graph burning, edge subdivision, midpoint seeding, lifting bound, bidirectional separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We compare the weighted burning number b_(w)(G) of a connected graph G = (V, E, w) with positive integer edge weights with the unweighted burning number b(Sub (G)) of its canonical unit-weight subdivision Sub (G) (replacing each edge e of weight w(e) by a path of w(e) unit edges). First, we prove the universal lifting bound b_(w)(G) ≤ 2 b(Sub (G)) − 1 for every connected weighted graph G (and refine it to b_(w)(G) ≤ b(Sub (G)) + t when at most t internal vertices appear among the first b − 1 seeds, and to 2 b(Sub (G)) − 2 whenever |V| ≥ 2). Second, we prove that neither inequality b_(w)(G) ≤ b(Sub (G)) nor b(Sub (G)) ≤ b_(w)(G) holds for all connected weighted graphs G. On K₂(W), b_(w)(K₂(W)) = 2 remains constant while b(Sub(K_2(W))) = ⌈ √(W + 1) ⌉ → ∞. Conversely, we construct an explicit 6-vertex weighted tree T^(*) for which b(Sub (T^(*))) = 3 < 4 = b_(w)(T^(*)), demonstrating that midpoint seeding on subdivided even-weight edges can strictly accelerate burning. The theorems are proved by hand; 62 finite instances are audited by a pure-integer dual-solver script.

Open question. We know from Corollary (in the paper)(2) that b_(w)(G) ≤ 2 b(Sub (G)) − 2 for every connected weighted graph G with |V| ≥ 2, which is tight for K₂(1) (b = 2, b_(w) = 2) and for T^(*) (b = 3, b_(w) = 4). Whether 2b − 2 remains sharp for b ≥ 4 is open. We conjecture that b_(w)(G) ≤ b(Sub (G)) + 1 for every connected weighted graph G; this is sharp by T^(*). By Corollary (in the paper)(1), any counterexample would require an optimal subdivision schedule with at least two essential internal seeds …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-edge-subdivision-vs-metric-weighting-reproduction-1.0.2.zip |  | `c94e40d586b56912fc205a4ea8d07759f9b973cafd93db3aba97eb2b044bf171` | [Zenodo](https://zenodo.org/records/25675051/files/weighted-edge-subdivision-vs-metric-weighting-reproduction-1.0.2.zip?download=1) |
| Jung_2026_weighted-edge-subdivision-vs-metric-weighting.pdf |  | `585125f8e3b35a38ef1703a59dbd5447f9f02f0b4bc9273a08b1f3d077e73295` | [Zenodo](https://zenodo.org/records/25675051/files/Jung_2026_weighted-edge-subdivision-vs-metric-weighting.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675051](https://doi.org/10.5281/zenodo.25675051) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25667954](https://doi.org/10.5281/zenodo.25667954) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25651916](https://doi.org/10.5281/zenodo.25651916) |

## Cite

```bibtex
@misc{jung25651915,
  author = {Jung, Henry Chan},
  title = {Weighted Edge Subdivision vs. Metric Weighting in Graph Burning: Bidirectional Separation and the 2b - 1 Lifting Theorem},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25675051}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
