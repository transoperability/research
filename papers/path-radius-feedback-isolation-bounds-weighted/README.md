# Path-Radius Feedback Isolation Bounds for Weighted Graphs with Star-Bush Components

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25702504](https://doi.org/10.5281/zenodo.25702504) · [All versions: 10.5281/zenodo.25625766](https://doi.org/10.5281/zenodo.25625766) · [Zenodo record](https://zenodo.org/records/25702504)

**Keywords:** graph burning, path-radius decomposition, bottleneck isolation, star-bush graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why does linear-forest feedback isolation suffer an additive Θ(m) penalty when a graph contains high-degree star bushes K_(1, m), and how can we eliminate that degree explosion? Extending our weighted-graph burning series (rooted at Concept DOI 10.5281/zenodo.25064290; this paper’s Concept DOI is 10.5281/zenodo.25625766), we generalize linear-forest feedback sets to path–radius feedback decompositions. Given any n-vertex weighted graph G = (V, E, w) and any bottleneck set S ⊆ V of size s = |S| such that G − S partitions into c_(p) path components (totaling n_(p) vertices with maximum weight W^(′)) and c_(r) bounded-radius components C₁, …, C_(c_(r)) with weighted broadcast radii ρ_(j) = ρ_(w)(C_(j)), we prove b_(w)(G) ≤ max {max_(1 ≤ j ≤ c_(r))(j + ρ_([j])), c_(r) + s + R_(p)^(*)} ≤ c_(r) + max {ρ, s + R_(p)}, where ρ_([1]) ≥ … ≥ ρ_([c_(r)]) sorts the radii descending, ρ = ρ_([1]), R_p = ⌈n_pW'⌉ + c_p - 1 for c_(p) ≥ 1 (0 otherwise), and R_(p)^(*) ≤ R_(p) is the exact uniform-W^(′) path-forest burning number. We include a self-contained majorization proof of R_(p)^(*) ≤ R_(p). For star bushes K_(1, m_(j)), sorting center weights a_([j]) = w(r_([j])) descending eliminates both leaf-count and leaf-weight blow-up, tightening the best linear-forest bound on K_(1,100) attached to a weight-100 hub from 101 down to the exact value b_(w)(G) = 2.

Open question. The exact value R_(p)^(*) is the burning number of a uniform-W^(′) path forest, so computing it is NP-hard already for W^(′) = 1 [cited in the paper] and polynomial-time only for fixed c_(p) [cited in the paper]. Can R_(p)^(*) be approximated within an additive constant as a function of the path-length multiset and W^(′), and what is the best approximation ratio for W^(′) > 1?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| path-radius-feedback-isolation-bounds-weighted-reproduction-1.0.5.zip |  | `c417e855ecec70710b146c166c19daa07fc9f25e448c926d75df848bfe02ec03` | [Zenodo](https://zenodo.org/records/25702504/files/path-radius-feedback-isolation-bounds-weighted-reproduction-1.0.5.zip?download=1) |
| Jung_2026_path-radius-feedback-isolation-bounds-weighted.pdf |  | `b9cca2b1b00fa362885fa6c39abbcf358457123e153371e160b67f644d777bb1` | [Zenodo](https://zenodo.org/records/25702504/files/Jung_2026_path-radius-feedback-isolation-bounds-weighted.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0, 0) unique_witnesses=6 thm1=5 cor2=3 sched=18 neg=2 rp_star=2 het=2 h4_global=1 lem1=`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25702504](https://doi.org/10.5281/zenodo.25702504) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25701320](https://doi.org/10.5281/zenodo.25701320) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25688168](https://doi.org/10.5281/zenodo.25688168) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675346](https://doi.org/10.5281/zenodo.25675346) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665958](https://doi.org/10.5281/zenodo.25665958) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625767](https://doi.org/10.5281/zenodo.25625767) |

## Cite

```bibtex
@misc{jung25625766,
  author = {Jung, Henry Chan},
  title = {Path-Radius Feedback Isolation Bounds for Weighted Graphs with Star-Bush Components},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25702504}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
