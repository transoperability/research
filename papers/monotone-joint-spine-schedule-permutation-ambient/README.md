# Monotone Joint Spine-and-Schedule Permutation Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25773395](https://doi.org/10.5281/zenodo.25773395) · [All versions: 10.5281/zenodo.25623492](https://doi.org/10.5281/zenodo.25623492) · [Zenodo record](https://zenodo.org/records/25773395)

**Keywords:** weighted graph burning, joint permutation absorption, B2AGI, Transoperability, Theory of Transoperability, ToT, monotone joint spine

## Abstract

In edge-weighted graph burning on simple graphs, spanning-tree spine decompositions fix a c_(r)-vertex spine activator tuple U = (u₁, …, u_(c_(r))) in rounds 1, …, c_(r) and append post-spine activators π_(≤ k) = (z₁, …, z_(k)) in rounds c_(r) + 1, …, c_(r) + k. Even when π_(≤ k) is permuted over the trailing k rounds, spine-first scheduling forces every post-spine hub to wait at least c_(r) rounds, capping its ambient radius at k − 1 instead of c_(r) + k − 1. We remove this barrier by introducing the monotone joint spine-and-schedule permutation ambient absorption functional M_(π)^(joint)(k), which minimizes the unabsorbed vertex count over the full symmetric group S_(c_(r) + k) acting jointly on 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)). We prove that all seven levels of the absorption hierarchy are monotone non-increasing in k, establish the soundness bound b_(w)(G) ≤ min (n, c_(r) + min_(k ≥ 0)(k + M_(π)^(joint)(k))), and complete a seven-level pointwise dominance chain M_(π)^(joint)(k) ≤ M_(π)^(perm)(k) ≤ M_(π)^(cross)(k) ≤ M_(π)^(pipe)(k) ≤ M_(π)^(hyb)(k) ≤ M_(π)^(tree)(k) ≤ H_(π)(k). Pure-integer dual-solver (Dijkstra vs. Floyd–Warshall) verification constructs a simple 19-vertex weighted graph (edge list in Section 4) witnessing strict seven-level separation (1 < 6 < 7 < 9 < 10 < 11 < 12) with exact burning number b_(w)(G₁) = 5 and a simple 8-vertex witness W₂ where spine-schedule inversion closes the gap from M_(π)^(perm)(1) = 4 to M_(π)^(joint)(1) = 0 and achieves exact burning-number tightness b_(w)(W₂) = 3. A 13-vertex induced witness separates the seven levels consecutively as 0 < 1 < 2 < 3 < 4 < 5 < 6 with exact tightness at the original spine, and completeness extends to the pipe, cross, and perm levels, the hybrid level is genuinely intermediate (both endpoints of its interval and a strict interior value occur already at c_(r) = 1 on 8-vertex examples), while the tree level stops at max (b_(w)(T), c_(r)) and on the unit-weight path P_(m²) (1 ≤ c_(r) ≤ m) the static-H_(π) level attains min_U,π(c_r+_H^*)=c_r+⌈√(m^2-c_r^2)⌉, losing exactly c_(r) rounds iff c_(r)² < 2m − 1 and strictly fewer otherwise.

Open question. For which graph classes can M_(π)^(joint)(k) be evaluated faster than (c_(r) + k)! enumeration, e.g. by assignment or dynamic programming over ball radii?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_monotone-joint-spine-schedule-permutation-ambient.pdf |  | `cd6c7c822c75fdaa58b96fd482f1c85bf61ec89ebcdbaa61fe44a6d09b1a1365` | [Zenodo](https://zenodo.org/records/25773395/files/Jung_2026_monotone-joint-spine-schedule-permutation-ambient.pdf?download=1) |
| monotone-joint-spine-schedule-permutation-ambient-reproduction-1.0.9.zip |  | `e0857a6b0fa8f45991c062f8c2b44a10fc9ffb7a919732820d880871baa4fd97` | [Zenodo](https://zenodo.org/records/25773395/files/monotone-joint-spine-schedule-permutation-ambient-reproduction-1.0.9.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25773395](https://doi.org/10.5281/zenodo.25773395) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25737716](https://doi.org/10.5281/zenodo.25737716) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25721586](https://doi.org/10.5281/zenodo.25721586) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25707274](https://doi.org/10.5281/zenodo.25707274) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25700311](https://doi.org/10.5281/zenodo.25700311) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25691725](https://doi.org/10.5281/zenodo.25691725) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25675511](https://doi.org/10.5281/zenodo.25675511) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25666809](https://doi.org/10.5281/zenodo.25666809) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626670](https://doi.org/10.5281/zenodo.25626670) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623493](https://doi.org/10.5281/zenodo.25623493) |

## Cite

```bibtex
@misc{jung25623492,
  author = {Jung, Henry Chan},
  title = {Monotone Joint Spine-and-Schedule Permutation Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25773395}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
