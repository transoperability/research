# Minimum call counts for small graphs in bidirectional epistemic gossip

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25639851](https://doi.org/10.5281/zenodo.25639851) · [All versions: 10.5281/zenodo.24705597](https://doi.org/10.5281/zenodo.24705597) · [Zenodo record](https://zenodo.org/records/25639851) · [한국어](README_KO.md)

**Keywords:** epistemic gossip, communication graphs, breadth-first search, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the bidirectional epistemic gossip problem of Cooper, Herzig, Maffre, Maris and Régnier, we determine 17 minimum call counts at depths one through three on graphs with four to six vertices. At depth two the paths on four, five and six vertices require 7, 10 and 13 calls, respectively, attaining the upper bound of their Proposition 2. Breadth-first search establishes minimality by exhausting the fluent states reachable in fewer calls. Starting the induction of their Theorem 4 from the depth-one minimum of the graph gives the lower bound m(G, d) ≥ m(G, 1) + (d − 1)(n − 2); we prove it in full via reflexive self-knowledge and single-knower propagation. It settles m(P_(n), d) = 1 + (d + 1)(n − 2) for all n ≥ 4 and d ≥ 1 and gives m(G, d) ≥ 1 + (d + 1)(n − 2) for every connected C₄-free graph on n ≥ 4 vertices. A direct bridge-cut analysis of endpoint information flow at depth two shows why every optimal path protocol has edge-call multiplicities (2, 3, …, 3, 2), explaining the counts 7, 10, 13. A Python verifier checks 25 explicit protocols, and a second verifier checks the propagation invariants, unique P₄ and P₅ edge-multiplicity patterns, and minimal boundary cases. Verified DRAT refutations establish unsatisfiability of two archived formulas. The depth-two minimum on the seven-vertex spider tree S (16 ≤ m(S, 2) ≤ 17) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| metaphysica-gossip-c4free-optimal-reproduction-1.0.3.zip | 991,525 | `3c7fbef2e692051954f459305f3c6c2ffcb42308325d838868475f3c1a2e302c` | [Zenodo](https://zenodo.org/records/25639851/files/metaphysica-gossip-c4free-optimal-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_metaphysica-gossip-c4free-optimal.pdf](Jung_2026_metaphysica-gossip-c4free-optimal.pdf) | 131,479 | `79d96983dad37ffc2720b595bb25ca48ec550bed3469b8a4e3f1fca8d4ed4e93` | [Zenodo](https://zenodo.org/records/25639851/files/Jung_2026_metaphysica-gossip-c4free-optimal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gossip_c4free.py` (-ISB, -ISBO): `PASS: verify_gossip_c4free (-O immune): 25/25 protocols PASS, 17 exact BFS optima matched, 25/25 truncation rejections +`
- `verify_path_propagation.py` (-ISB, -ISBO): `PASS: verify_path_propagation (5-ZERO, -O immune): BFS states checked (67,197,3856,542,1079), 0 self-knowledge/propagati`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25639851](https://doi.org/10.5281/zenodo.25639851) |

## Cite

```bibtex
@misc{jung24705597,
  author = {Jung, Henry Chan},
  title = {Minimum call counts for small graphs in bidirectional epistemic gossip},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639851}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
