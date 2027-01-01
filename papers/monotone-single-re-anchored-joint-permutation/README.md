# Single-vertex replacement and schedule permutation in edge-weighted graph burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25745054](https://doi.org/10.5281/zenodo.25745054) · [All versions: 10.5281/zenodo.25623521](https://doi.org/10.5281/zenodo.25623521) · [Zenodo record](https://zenodo.org/records/25745054)

**Keywords:** edge-weighted graph burning, schedule permutation, B2AGI, Transoperability, Theory of Transoperability, ToT, single-vertex replacement

## Abstract

Joint spine-and-schedule permutation absorption M_(π)^(joint)(k) optimizes the burning order of a fixed activator tuple 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) over the symmetric group S_(c_(r) + k), yet remains constrained to activators drawn solely from the initial spine U and schedule prefix π_(≤ k). When an external vertex h ∈ V 𝒜(k) dominates an unabsorbed cluster while some element of 𝒜(k) is redundant, fixed-set permutation cannot exploit h. We introduce the single-replacement functional M_(π)^(reanch)(k), which allows replacing at most one activator in 𝒜(k) by any vertex v ∈ V prior to optimizing over S_(c_(r) + k). We prove that M_(π)^(reanch)(k) is monotone non-increasing for all k ≥ 0 (extending as a corollary to q-coordinate replacement for every q ≥ 0), satisfies the soundness bound b_(w)(G) ≤ c_(r) + min_(k)(k + M_(π)^(reanch)(k)), and extends the pointwise dominance hierarchy to eight levels. Pure-integer dual-APSP verification constructs a 23-vertex edge-weighted graph witnessing simultaneous eight-level strict separation (3 < 7 < 11 < 12 < 15 < 16 < 17 < 18) and an 8-vertex witness where single replacement closes the gap from M_(π)^(joint)(1) = 5 to M_(π)^(reanch)(1) = 0 and achieves exact edge-weighted burning-number tightness b_(w)(W₂) = 3.

Open question. Which graphs on s + 2 vertices make the final replacement step M_(π)^((s − 1))(k) > M_(π)^((s))(k) strict?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-single-re-anchored-joint-permutation-reproduction-1.0.4.zip |  | `da6c9ad30387cbebda2dc68ea666fafd3c0d8de3e19437806b68d17ea848606e` | [Zenodo](https://zenodo.org/records/25745054/files/monotone-single-re-anchored-joint-permutation-reproduction-1.0.4.zip?download=1) |
| Jung_2026_monotone-single-re-anchored-joint-permutation.pdf |  | `a100aabdfd8164d7cba5258b1ed076c4714a8fa240ad3cc9f59ed215b7fd5f8e` | [Zenodo](https://zenodo.org/records/25745054/files/Jung_2026_monotone-single-re-anchored-joint-permutation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25745054](https://doi.org/10.5281/zenodo.25745054) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25734443](https://doi.org/10.5281/zenodo.25734443) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25726827](https://doi.org/10.5281/zenodo.25726827) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25704643](https://doi.org/10.5281/zenodo.25704643) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623522](https://doi.org/10.5281/zenodo.25623522) |

## Cite

```bibtex
@misc{jung25623521,
  author = {Jung, Henry Chan},
  title = {Single-vertex replacement and schedule permutation in edge-weighted graph burning},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25745054}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
