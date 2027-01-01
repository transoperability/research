# Star or ring, strict or weak: how one defector spreads under majority rules

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25685541](https://doi.org/10.5281/zenodo.25685541) · [All versions: 10.5281/zenodo.25526355](https://doi.org/10.5281/zenodo.25526355) · [Zenodo record](https://zenodo.org/records/25685541)

**Keywords:** majority contagion, dynamic monopoly, strict majority, weak majority, trees, regular graphs, public-goods game, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When does a single initially active vertex (a defector) convert a finite simple graph under synchronous, monotone majority contagion? We give complete characterizations for all finite trees and all finite d-regular graphs under both strict (2|N(v) ∩ S_(t)| > d(v)) and weak (2|N(v) ∩ S_(t)| ≥ d(v) with d(v) > 0) majority rules. On any tree T with single seed v₀, strict majority halts in at most one step at S^(*) = {v₀} ∪ {u ∈ N(v₀): d(u) = 1} (for n ≥ 3; the same formula holds verbatim for n ≤ 2), so for n ≥ 3 full takeover occurs if and only if T ≅ K_(1, n − 1) and v₀ is the hub; a leaf seed with n ≥ 4 never spreads. Under weak majority on any tree T, the fixed point S^(*) is the connected component of v₀ after deleting all vertices of degree at least 3 other than v₀, so full takeover occurs if and only if T is a path or a spider graph (including stars K_(1, n − 1) for n ≥ 4, i.e., one vertex of degree ≥ 3 with paths of length ≥ 1 attached) seeded at its center. For trivial degrees, d = 0 never spreads and d = 1 (a matching) spreads exactly to the seed’s matched pair under both rules. On every d-regular graph with d ≥ 2 under strict majority, and every d-regular graph with d ≥ 3 under weak majority, a single seed never spreads (|S^(*)| = 1, t = 0). On the connected 2-regular cycle C_(n) (n ≥ 3) under weak majority, a single seed converts all n vertices in ⌊n/2⌋ steps. We also record the exact integer dilemma window 1 < r < N (containing N − 2 integers) for the linear public-goods game alongside the pairwise graph-cooperation threshold b/c > k of Ohtsuki et al. (2006) for death–birth updating under weak selection and large population size (whereas imitation updating yields b/c > k + 2 and birth–death updating never favours cooperation). The finite claims of Theorems and and Proposition are checked on representative finite cases by a standard-library Python script covering n = 3–40 for stars and cycles, all 1,440 labeled trees on n = 3–6 vertices, five d-regular graphs with d ≥ 3, and N ∈ {3, 4, 5, 8, 10, 20, 50} for the public-goods game; the Q₃, triangular-prism, Q₄, and Petersen-graph counts of Section 7 (along with n ≤ 2 trees and the K_(1, 3) two-leaf example) are verified by exact enumeration in the same script.

Open question. Open: For finite simple d-regular graphs (d ≥ 3) under weak majority, how do the extremal minimum dynamic-monopoly sizes (over all n-vertex d-regular graphs, with and without a prescribed step bound T ≥ 1) grow with n, d, and T? The minimum is graph-dependent already at d = 3: the triangular prism needs 2 seeds, while Q₃ and the Petersen graph need 3. Start here: The smallest non-trivial d-regular case beyond d = 2 is 3-regular (cubic) graphs on n = 6, 8, 10 vertices with seed size |S₀| = 2. One can reuse run_cascade in verify_majority_cascades.py directly with make_circulant(n,...) or any …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| star-or-ring-strict-or-weak-reproduction-1.0.5.zip |  | `7be46eda0acc67ff27265e6c2a04b9c60150754f05a0870c47091557f43ac84e` | [Zenodo](https://zenodo.org/records/25685541/files/star-or-ring-strict-or-weak-reproduction-1.0.5.zip?download=1) |
| Jung_2026_star-or-ring-strict-or-weak.pdf |  | `ee3487b1b86315ab33ef9c911ebffc72dd3d43004bdcd23cdcfc4def8c0eae25` | [Zenodo](https://zenodo.org/records/25685541/files/Jung_2026_star-or-ring-strict-or-weak.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_majority_cascades.log`, `verify_majority_cascades.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_l29.py` (-ISB, -ISBO): `L29 PASS n=3..40; ring weak majority time floor(n/2); n=8 -> (8, 4)`
- `verify_majority_cascades.py` (-ISB, -ISBO): `prism_2seed=6/15 Q3_2seed=0/28 Q3_3seed=32/56 Q4_2seed=0/120 Q4_3seed=144/560 Petersen_2seed=0/45 Petersen_3seed=20/120 `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25685541](https://doi.org/10.5281/zenodo.25685541) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25670022](https://doi.org/10.5281/zenodo.25670022) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643072](https://doi.org/10.5281/zenodo.25643072) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25629368](https://doi.org/10.5281/zenodo.25629368) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615906](https://doi.org/10.5281/zenodo.25615906) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25526356](https://doi.org/10.5281/zenodo.25526356) |

## Cite

```bibtex
@misc{jung25526355,
  author = {Jung, Henry Chan},
  title = {Star or ring, strict or weak: how one defector spreads under majority rules},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25685541}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
