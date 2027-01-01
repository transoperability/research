# The Eight-Plateau Breakdown Staircase and Refutation of the Length-11 Trigger Law for Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25581829](https://doi.org/10.5281/zenodo.25581829) · [All versions: 10.5281/zenodo.25535537](https://doi.org/10.5281/zenodo.25535537) · [Zenodo record](https://zenodo.org/records/25581829)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, eight-plateau breakdown staircase, refutation, length-11 trigger law

## Abstract

We compute by exact rational arithmetic the complete maximal failing gap k_(max)(m)—maximal over all k for the truncated search c − k ∈ [2, 49] in the definition below—and its exact non-positive window [c_(min)(m), c_(max)(m)] for the alternating m-th forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) across all 85 consecutive orders 6 ≤ m ≤ 90. Earlier computation up to m = 24 (with the jump into m = 25) observed three jumps (m ∈ {10, 17, 25}) that suggested two simple laws: that every jump is triggered when the top-gap window length hits L(m − 1) = 11, and that every jump resets the length to L(m) = 3. We show that extending the exact audit to m = 90 exposes an eight-plateau staircase with offsets o ∈ {0, …, 7} and jumps at m ∈ {10, 17, 25, 35, 48, 65, 85}, refuting both conjectures: the pre-jump ceiling grows as (11, 11, 11, 12, 13, 15, 18)—already failing at m = 33, where L(33) = 11 triggers no jump—and the reset lengths vary as (3, 3, 3, 2, 2, 3, 4). Moreover, the six complete interior plateau durations are (7, 8, 10, 13, 17, 20): the five-point coincidence D_(o) = 7 + C(o, 2) matches 1 ≤ o ≤ 5 exactly but breaks at o = 6, where the jump occurs two orders earlier than predicted (m = 85 rather than m = 87). Every claim is verified by a standalone pure standard-library rational script with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_eight-plateau-breakdown-staircase-refutation-length.pdf |  | `39c65b6a9f223eb2697db6be3e78bb4277518431a93260a99ad410773f083763` | [Zenodo](https://zenodo.org/records/25581829/files/Jung_2026_eight-plateau-breakdown-staircase-refutation-length.pdf?download=1) |
| eight-plateau-breakdown-staircase-refutation-length-reproduction-1.0.3.zip |  | `cfd2bc1e4beeeed3b59aadf66b769966dee566e6aeabf0774aeecd029c1ce412` | [Zenodo](https://zenodo.org/records/25581829/files/eight-plateau-breakdown-staircase-refutation-length-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_allk_h135.py`, `verify_h135.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_allk_h135.py` (-ISB, -ISBO): `[PASS] Thm1_all_k_maximality (zero non-positive across all k > k_max)`
- `verify_h135.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25581829](https://doi.org/10.5281/zenodo.25581829) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25564896](https://doi.org/10.5281/zenodo.25564896) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25555589](https://doi.org/10.5281/zenodo.25555589) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25535538](https://doi.org/10.5281/zenodo.25535538) |

## Cite

```bibtex
@misc{jung25535537,
  author = {Jung, Henry Chan},
  title = {The Eight-Plateau Breakdown Staircase and Refutation of the Length-11 Trigger Law for Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25581829}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
