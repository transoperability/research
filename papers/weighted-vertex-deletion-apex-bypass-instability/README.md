# textbfWeighted Vertex Deletion and Apex-Bypass Instability in Graph Burning: Exact Bounds, Pendant Stability, and the lfloorsqrtmrfloor+1 Fan Law

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25398158](https://doi.org/10.5281/zenodo.25398158) · [All versions: 10.5281/zenodo.25398157](https://doi.org/10.5281/zenodo.25398157) · [Zenodo record](https://zenodo.org/records/25398158)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, textbfweighted vertex deletion, apex-bypass instability, graph burning

## Abstract

We characterize the behavior of the weighted burning number b_(w)(G) under single-vertex deletion G − v (for non-cut vertices v). First, we prove the universal upper bound b_(w)(G) ≤ b_(w)(G − v) + 1, together with an explicit connected family H_(L, W) achieving tightness for all L ≥ 1 and W ≥ L. Second, we show that for every pendant (degree-1) vertex v of any connected weighted graph G—in particular, every leaf of any weighted tree—the two-sided stability law b_(w)(G − v) ≤ b_(w)(G) ≤ b_(w)(G − v) + 1 holds. Third, for non-pendant deletions we derive the exact closed-form identity for the weighted fan F_(m, W) = P_(m)(1)+_(W)K₁(v): b_w(F_m,W)=min(√(m)+1, W+1) for all m, W ≥ 1, revealing an exact square-number +1 parity jump over √(m) and an unbounded deletion blow-up b_(w)(F_(m, W) − v) − b_(w)(F_(m, W)) → ∞. All results are verified across 544 exact checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_weighted-vertex-deletion-apex-bypass-instability.pdf |  | `9b84c2978fc76d0d2670620ce6b4a87e0097efa1514e92cd358a33a052d3414e` | [Zenodo](https://zenodo.org/records/25398158/files/Jung_2026_weighted-vertex-deletion-apex-bypass-instability.pdf?download=1) |
| weighted-vertex-deletion-apex-bypass-instability-reproduction-1.0.0.zip |  | `99643ac4fce98b722837eafa985bc2263e4835a45563e857b1e880493e3dc2f3` | [Zenodo](https://zenodo.org/records/25398158/files/weighted-vertex-deletion-apex-bypass-instability-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `manuscript.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CHECKS=544 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398158](https://doi.org/10.5281/zenodo.25398158) |

## Cite

```bibtex
@misc{jung25398157,
  author = {Jung, Henry Chan},
  title = {textbfWeighted Vertex Deletion and Apex-Bypass Instability in Graph Burning: Exact Bounds, Pendant Stability, and the lfloorsqrtmrfloor+1 Fan Law},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25398158}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
