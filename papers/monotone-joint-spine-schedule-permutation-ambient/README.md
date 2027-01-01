# Monotone Joint Spine-and-Schedule Permutation Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25626670](https://doi.org/10.5281/zenodo.25626670) · [All versions: 10.5281/zenodo.25623492](https://doi.org/10.5281/zenodo.25623492) · [Zenodo record](https://zenodo.org/records/25626670)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, joint permutation absorption, monotone joint spine

## Abstract

In weighted graph burning, spanning-tree spine decompositions fix a c_(r)-vertex spine activator tuple U = (u₁, …, u_(c_(r))) in rounds 1, …, c_(r) and append post-spine activators π_(≤ k) = (z₁, …, z_(k)) in rounds c_(r) + 1, …, c_(r) + k. Even when π_(≤ k) is permuted over the trailing k rounds, spine-first scheduling forces every post-spine hub to wait at least c_(r) rounds, capping its ambient radius at k − 1 instead of c_(r) + k − 1. We remove this barrier by introducing the monotone joint spine-and-schedule permutation ambient absorption functional M_(π)^(joint)(k), which minimizes the unabsorbed vertex count over the full symmetric group S_(c_(r) + k) acting jointly on 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)). We prove that M_(π)^(joint)(k) is monotone non-increasing in k, satisfies the soundness bound b_(w)(G) ≤ c_(r) + min_(k)(k + M_(π)^(joint)(k)), and completes a seven-level pointwise dominance chain M_(π)^(joint)(k) ≤ M_(π)^(perm)(k) ≤ M_(π)^(cross)(k) ≤ M_(π)^(pipe)(k) ≤ M_(π)^(hyb)(k) ≤ M_(π)^(tree)(k) ≤ H_(π)(k). Pure-integer dual-solver verification constructs a 17-vertex weighted graph witnessing strict seven-level separation (1 < 5 < 6 < 9 < 10 < 11 < 12) and an 8-vertex witness where spine-schedule inversion closes the gap from M_(π)^(perm)(1) = 4 to M_(π)^(joint)(1) = 0 and achieves exact burning-number tightness b_(w)(G) = 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_monotone-joint-spine-schedule-permutation-ambient.pdf](Jung_2026_monotone-joint-spine-schedule-permutation-ambient.pdf) | 92,291 | `8068d8c806f5b99023ac872d3751df00ee10841ef5be8dd4b97387025a0eaa0a` | [Zenodo](https://zenodo.org/records/25626670/files/Jung_2026_monotone-joint-spine-schedule-permutation-ambient.pdf?download=1) |
| monotone-joint-spine-schedule-permutation-ambient-reproduction-1.0.1.zip | 100,836 | `86e75ace84751e60ee4b31dbbd625ce49a108f8c84b5dd7fb7123759dbe3566a` | [Zenodo](https://zenodo.org/records/25626670/files/monotone-joint-spine-schedule-permutation-ambient-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626670](https://doi.org/10.5281/zenodo.25626670) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623493](https://doi.org/10.5281/zenodo.25623493) |

## Cite

```bibtex
@misc{jung25623492,
  author = {Jung, Henry Chan},
  title = {Monotone Joint Spine-and-Schedule Permutation Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626670}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
