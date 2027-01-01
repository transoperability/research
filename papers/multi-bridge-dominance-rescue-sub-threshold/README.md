# Multi-Bridge Dominance Rescue of Unattached-Vertex Vetoes in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25658412](https://doi.org/10.5281/zenodo.25658412) · [All versions: 10.5281/zenodo.25622824](https://doi.org/10.5281/zenodo.25622824) · [Zenodo record](https://zenodo.org/records/25658412)

**Keywords:** dominating set, hedonic games, coalition stability, multi-bridge rescue, average-degree-equalized payoff, graph theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. When each attachment vertex u ∈ M is restricted to at most one external bridge (b^(ext)(u) ∈ {0, 1}), every unattached vertex y ∈ M A satisfies B^(nbr)(y) ≤ d_(M)(y). Consequently, on any d-regular module M of size t in an N-vertex graph with N > (d + 1)t + d, no single-bridge attachment with A ⊊ M (equivalently k < t) can prevent unattached-vertex peeling. Permitting multi-bridge attachments (b^(ext)(u) ≥ 2) breaks this ceiling: placing b^(ext)(u) = b^(*)(N, t, d):= ⌈(d + 1)(N − t)/(N + 1)⌉ bridges on each vertex of a minimum dominating set D ⊆ M (|D| = γ(M)) guarantees B^(nbr)(y) ≥ b^(*) for every y ∈ M D using k = γ(M) b^(*) total bridges. Moreover, multi-bridge concentration can beat the single-bridge threshold k_(reg) (for unattached-vertex vetoes; attached vertices may still peel depending on core wiring, e.g. k = 3 < 4 = k_(reg) on P₇ + K_(2, 2, 2)), whereas concentrating all bridges on one vertex fails whenever d < t − 1. Method. We combine the unattached-vertex veto criterion with dominating-set weight allocations, explicit core-endpoint wiring checks, and exhaustive single-bridge impossibility scans. Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic) confirms 126 ceiling-boundary checks (d = 1, …, 6), dominating-set and unattached/attached-vertex checks on P₁₉ + C₆, P₁₉ + K_(3, 3) (both disjoint and shared-endpoint wirings), and P₇ + K_(2, 2, 2) (N = 13), domination numbers γ(M) = 2, ILP optima k_(ILP) ∈ {5, 3, 3}, and 2 negative controls (including all 62 single-bridge subsets on P₁₉ + C₆) with zero dual-mode (-I -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_multi-bridge-dominance-rescue-sub-threshold.pdf |  | `da8daa895231396fae6267cb9a58bb9847c83a8089d0df53e8fa111bc2d35a62` | [Zenodo](https://zenodo.org/records/25658412/files/Jung_2026_multi-bridge-dominance-rescue-sub-threshold.pdf?download=1) |
| multi-bridge-dominance-rescue-sub-threshold-reproduction-1.0.1.zip |  | `d1cd014dbec5cfa4fe1c85679afef30ef90d2f945980b977ecfedb2ed95c8990` | [Zenodo](https://zenodo.org/records/25658412/files/multi-bridge-dominance-rescue-sub-threshold-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multibridge_dominance.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multibridge_dominance.py` (-ISB, -ISBO): `THM1_CHECKS=126 THM2_CHECKS=18 THM3_CHECKS=6 GAMMA_ILP_CHECKS=6 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25658412](https://doi.org/10.5281/zenodo.25658412) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622825](https://doi.org/10.5281/zenodo.25622825) |

## Cite

```bibtex
@misc{jung25622824,
  author = {Jung, Henry Chan},
  title = {Multi-Bridge Dominance Rescue of Unattached-Vertex Vetoes in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25658412}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
