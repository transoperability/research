# Involution-Count Obstructions, Non-Normal Transversals, and Hybrid Resolvability Across All 14 Groups of Order 16

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25602131](https://doi.org/10.5281/zenodo.25602131) · [All versions: 10.5281/zenodo.25316404](https://doi.org/10.5281/zenodo.25316404) · [Zenodo record](https://zenodo.org/records/25602131)

**Keywords:** almost collision-flat universal hashing, group-difference arrays, Sidon sets, non-abelian groups, parallel classes, groups of order 16, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In our companion ternary study and the exhaustive classification below, cyclic groups ℤ/q²ℤ (q = 3, 4) forbid parallel classes whereas (ℤ/qℤ)² force complete resolvability. Here we classify all 14 isomorphism classes of finite groups of order 16 (five abelian and nine non-abelian). First, we prove a universal involution-count obstruction: for any finite group G of order q² (q ≥ 3), every Sidon-q block omits Inv(G):= {g ∈ G {e}: g² = e}, so |Inv(G)| > q − 1 forbids any 1/q-almost collision-flat universal (ACFU) partition; this eliminates seven groups of order 16 immediately. Second, we prove secondary telescoping and commutator-sign obstructions eliminating ℤ/8ℤ × ℤ/2ℤ and ℤ/4ℤ ⋊ ℤ/4ℤ at |Inv(G)| = 3, and sharpen subgroup transversal resolvability to arbitrary (possibly non-normal) subgroups H ≤ G of order q. Third, combining the classical classification of groups of order 16 with exhaustive exact verification establishes a four-regime taxonomy across order 16: nine obstruction groups (0 arrays), three purely resolvable groups ((ℤ/4ℤ)², M₁₆, and Q₈ × C₂, with 6,144, 3,072, and 43,008 ordered 1/4-ACFU partitions, all 4K₄), one purely non-resolvable group (ℤ/16ℤ, 9,216 ordered partitions, all K₄-free), and one hybrid mixed-resolvability group (Q₁₆, 657,408 ordered partitions: 208,896 purely K₄-free, 393,216 mixed with two 4K₄ and two K₄-free layers, and 55,296 purely 4K₄).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_involution-count-obstructions-non-normal-transversals.pdf](Jung_2026_involution-count-obstructions-non-normal-transversals.pdf) | 108,488 | `94058f8605dcb0296a0eb0af9ac3c6dacbb5659e0d477a4f083921f75d506817` | [Zenodo](https://zenodo.org/records/25602131/files/Jung_2026_involution-count-obstructions-non-normal-transversals.pdf?download=1) |
| involution-count-obstructions-non-normal-transversals-reproduction-1.0.2.zip | 120,818 | `06474993282c94aedbd3bba5a7c2d37af6a77a5d957e092b74f5141ed6e29661` | [Zenodo](https://zenodo.org/records/25602131/files/involution-count-obstructions-non-normal-transversals-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_order16_acfu.py` (-ISB, -ISBO): `ORDER16_ACFU_PASS unique_sigs=14 inv_abelian=14/14 q16_omitted=128+128+64x4 q16_primal_dual_mismatch=0 z16_parts=9216 z4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25602131](https://doi.org/10.5281/zenodo.25602131) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548259](https://doi.org/10.5281/zenodo.25548259) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25316405](https://doi.org/10.5281/zenodo.25316405) |

## Cite

```bibtex
@misc{jung25316404,
  author = {Jung, Henry Chan},
  title = {Involution-Count Obstructions, Non-Normal Transversals, and Hybrid Resolvability Across All 14 Groups of Order 16},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602131}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
