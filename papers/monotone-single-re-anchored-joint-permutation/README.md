# Monotone Single-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25623522](https://doi.org/10.5281/zenodo.25623522) · [All versions: 10.5281/zenodo.25623521](https://doi.org/10.5281/zenodo.25623521) · [Zenodo record](https://zenodo.org/records/25623522)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, re-anchored permutation absorption, monotone single-re-anchored joint permutation ambient absorption

## Abstract

Joint spine-and-schedule permutation ambient absorption M_(π)^(joint)(k) optimizes the burning order of a fixed activator tuple 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) over the symmetric group S_(c_(r) + k), yet remains constrained to activators drawn solely from the initial spine U and schedule prefix π_(≤ k). When an external ambient hub h ∈ V 𝒜(k) dominates an unabsorbed cluster while some element of 𝒜(k) is redundant, fixed-set permutation cannot exploit h. We introduce the monotone single-re-anchored joint permutation ambient absorption functional M_(π)^(reanch)(k), which allows replacing at most one activator in 𝒜(k) by any vertex v ∈ V prior to optimizing over S_(c_(r) + k). We prove that M_(π)^(reanch)(k) is monotone non-increasing for all k ≥ 0, satisfies the soundness bound b_(w)(G) ≤ c_(r) + min_(k)(k + M_(π)^(reanch)(k)), and extends the pointwise dominance hierarchy to eight strictly separable levels. Pure-integer dual-solver verification constructs a 23-vertex weighted graph witnessing simultaneous eight-level separation (3 < 7 < 11 < 12 < 15 < 16 < 17 < 18) and an 8-vertex witness where single re-anchoring closes the gap from M_(π)^(joint)(1) = 5 to M_(π)^(reanch)(1) = 0 and achieves exact burning-number tightness b_(w)(G) = 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-single-re-anchored-joint-permutation-reproduction-1.0.0.zip | 99,044 | `0d9da3ba8e2a9a16149d5e8721880f7d89dda9369d7820b175259efe31d4cc7d` | [Zenodo](https://zenodo.org/records/25623522/files/monotone-single-re-anchored-joint-permutation-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_monotone-single-re-anchored-joint-permutation.pdf](Jung_2026_monotone-single-re-anchored-joint-permutation.pdf) | 91,633 | `de676fa7bef7a3e3aaef48bbd0b9e9381dc419884d4d03f49f00cb7c6cc7a330` | [Zenodo](https://zenodo.org/records/25623522/files/Jung_2026_monotone-single-re-anchored-joint-permutation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623522](https://doi.org/10.5281/zenodo.25623522) |

## Cite

```bibtex
@misc{jung25623521,
  author = {Jung, Henry Chan},
  title = {Monotone Single-Re-Anchored Joint Permutation Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623522}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
