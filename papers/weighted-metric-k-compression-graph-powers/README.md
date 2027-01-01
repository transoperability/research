# Weighted Metric k-Compression and Graph Powers in Graph Burning: Exact Scaling Bounds, Star Tightness, and Path-Power Laws

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25653139](https://doi.org/10.5281/zenodo.25653139) · [All versions: 10.5281/zenodo.25653138](https://doi.org/10.5281/zenodo.25653138) · [Zenodo record](https://zenodo.org/records/25653139)

**Keywords:** weighted graph burning, metric k-compression, graph powers, star tightness, path powers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish exact scaling laws for the weighted burning number under metric k-compression G^([k]), the weighted analogue of the k-th graph power defined by d_(G^([k]))(u, v) = ⌈d_(G)(u, v)/k⌉ (u ≠ v). First, we prove the universal sandwich ⌈(b_(w)(G) − 1)/k⌉ + 1 ≤ b_(w)(G^([k])) ≤ b_(w)(G) for every connected integer-weighted graph G and every integer k ≥ 1, together with explicit star families achieving both extremes for all M ≥ 2 and k ≥ 1: the critical star T_(M, k) = S_(k(M − 1) + 1)(k(M − 1)) and the heavy star S_(M)(kM). Second, we derive the exact closed-form formula for compressed unit paths P_(n)^([k]) = P_(n)^(k): b_(w)(P_(n)^([k])) = min {M ≥ 1: kM(M − 1) + M ≥ n}, giving b_w(P_n^[k])=(√(n/k)) uniformly for 1 ≤ k ≤ n. Third, we contrast metric compression with the unweighted threshold-hop power G^(≤ R), showing that G^(≤ R) is connected if and only if G admits a spanning tree T with max_(e ∈ E(T))w(e) ≤ R (reducing to max_(e ∈ E(G))w(e) ≤ R for trees, though not for general metric weights). Exact integer checks confirm all statements on the tested grid.

Open question. For weighted trees with non-uniform edge lengths w: E → ℤ_(≥ 1), what is the exact burning number b_(w)(T^([k])) when k lies between min_(e)w(e) and max_(e)w(e)? Continuing Bonato–Janssen–Roshanbin’s [cited in the paper] burning-number conjecture under edge compression, does a path-like extremal family exist for every k ≥ 2? Start here. Run python3 -I -B verification/verify.py to reproduce all 1,372 checks, and extend path_power_formula to alternating (1, W)-weighted paths.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_weighted-metric-k-compression-graph-powers.pdf |  | `0f6809f03c4e9c1a3a492dc6bdc2243caa14572500896d39d45cccf61495b5be` | [Zenodo](https://zenodo.org/records/25653139/files/Jung_2026_weighted-metric-k-compression-graph-powers.pdf?download=1) |
| weighted-metric-k-compression-graph-powers-reproduction-1.0.0.zip |  | `724bc69b789e7944eda00c7f5c7f97eb5c288b55128bab467e2de03bf0eebe94` | [Zenodo](https://zenodo.org/records/25653139/files/weighted-metric-k-compression-graph-powers-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CHECKS=1372 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25653139](https://doi.org/10.5281/zenodo.25653139) |

## Cite

```bibtex
@misc{jung25653138,
  author = {Jung, Henry Chan},
  title = {Weighted Metric k-Compression and Graph Powers in Graph Burning: Exact Scaling Bounds, Star Tightness, and Path-Power Laws},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25653139}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
