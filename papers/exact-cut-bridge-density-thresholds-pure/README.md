# Exact Cut-Bridge Density Thresholds for Pure-Module Peeling in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25397621](https://doi.org/10.5281/zenodo.25397621) · [All versions: 10.5281/zenodo.25397620](https://doi.org/10.5281/zenodo.25397620) · [Zenodo record](https://zenodo.org/records/25397621)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact cut-bridge density thresholds, pure-module peeling, average-degree-equalized coalition games

## Abstract

Answer. Under the average-degree-equalized coalition payoff u_i(S) = (N+1)/(d_S(i)+1)(∑_j ∈ N_S(i) d_S(j) - 1) + (N - |S|) on an N-vertex graph G = (V, E), a t-clique pure module M = K_(t) attached to a connected core C by k cut-bridges cannot peel off via its unattached vertices if and only if the cut-bridge density satisfies (k)/(t) ≥ (N-t)/(N+1), equivalently k ≥ ⌈t(N − t)/(N + 1)⌉. Because t(N − t) is symmetric in t and N − t, two cliques K_(N − t) and K_(t) joined by k bridges share the exact same threshold k^(*) = ⌈t(N − t)/(N + 1)⌉ regardless of whether the bridges share one core hub or spread across distinct core hubs. Method. We establish a universal k-bridge pure-module peeling identity expressing (d_(M)(u) + 1)(d_(V)(u) + 1)(u_(u)(M) − u_(u)(V)) in purely local cut invariants (b^(ext), S^(ext), B^(nbr), Σ^(in)). Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic) confirms 504 instances of the universal identity, 297 grid points of the K_(t) threshold and k = t core-degree boundary, 14 exhaustive 2^(N) − 1 coalition scans on N ∈ {12, 13} (including the internal sub-cut boundary (K₄–K₃) + K₅), and 2 negative controls with zero dual-mode (-I -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-cut-bridge-density-thresholds-pure-reproduction-1.0.0.zip |  | `2fdb3d5dd084719004bad5a39089e15031d77a3f0d278d37057dfb7b57999685` | [Zenodo](https://zenodo.org/records/25397621/files/exact-cut-bridge-density-thresholds-pure-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-cut-bridge-density-thresholds-pure.pdf |  | `7aa45c0083ca8a071b37413069f94ca4d70bd6d7fabb6b5b932a3bbf950bea95` | [Zenodo](https://zenodo.org/records/25397621/files/Jung_2026_exact-cut-bridge-density-thresholds-pure.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_k_bridge_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k_bridge_avg_eq.py` (-ISB, -ISBO): `THM1_CHECKS=504 GRID_CHECKS=297 INSTANCE_CHECKS=14 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397621](https://doi.org/10.5281/zenodo.25397621) |

## Cite

```bibtex
@misc{jung25397620,
  author = {Jung, Henry Chan},
  title = {Exact Cut-Bridge Density Thresholds for Pure-Module Peeling in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397621}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
