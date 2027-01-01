# Exact Equilibrium Radius of a Fixed 120-Block Stack at Overhang 96/25: Single-Contact Upper Bound and Fixed-Force Cut Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25543272](https://doi.org/10.5281/zenodo.25543272) · [All versions: 10.5281/zenodo.25454633](https://doi.org/10.5281/zenodo.25454633) · [Zenodo record](https://zenodo.org/records/25543272)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact equilibrium radius, fixed 120-block stack, single-contact upper bound, overhang

## Abstract

How far can the horizontal positions of the blocks in a fixed 120-block stack be perturbed independently without breaking strict non-intersection or static equilibrium? We study a specific 120-block, 135-contact nonvertical 16-spine configuration whose rightmost block achieves overhang 96/25 = 3.84 over the table edge, with three counterweight towers of masses (1, 36, 51) rooted along the spine. Earlier published work by Jung constructed exact spinal overhangs for 32 through 60 blocks using vertical counterweight towers; the present arrangement belongs to a distinct nonvertical multi-tower geometry at N = 120. We determine its exact supremum uniform horizontal perturbation radius for strict geometry and static equilibrium: R^* = (49120686159)/(44000000000000) ≈ 0.0011163792308863637. The upper bound uses a single-contact moment obstruction on a 22-block sub-tower and holds under any nonnegative redistribution of vertical forces and contact moments, lying strictly below the geometric clearance cap R_(cap) = 1116379231/10¹² by exactly 1/(88 × 10¹¹). The matching lower bound keeps the original positive forces fixed and certifies strict positivity of both bounded-flow cut slacks on the open cube ∥δ∥_(∞) < R^(*) via concavity and exact four-state min-sum variable elimination in which each elimination produces a factor on at most 2 remaining variables. All checks are reproduced deterministically from the raw rational data using a standalone, standard-library Python script in exact integer and rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-equilibrium-radius-fixed-120-block-reproduction-1.0.2.zip |  | `1356fc44aa01b44b370a41d84f0864934212d4019f063f7d7e70c9707d400d5e` | [Zenodo](https://zenodo.org/records/25543272/files/exact-equilibrium-radius-fixed-120-block-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-equilibrium-radius-fixed-120-block.pdf |  | `b8c342beb552e28f5fd196b5cb2d7fbb771d93df76cf7b45af7a47418a9fd0ca` | [Zenodo](https://zenodo.org/records/25543272/files/Jung_2026_exact-equilibrium-radius-fixed-120-block.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_overhang120.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_overhang120.py` (-ISB, -ISBO): `BLOCKS=120 EDGES=135 FOOTPRINTS=268 CLEARANCES=203 TIP=96/25 CAP=1116379231/1000000000000 CAP_PAIR=B0|C1_1 R_STAR=491206`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25543272](https://doi.org/10.5281/zenodo.25543272) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25504425](https://doi.org/10.5281/zenodo.25504425) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25454634](https://doi.org/10.5281/zenodo.25454634) |

## Cite

```bibtex
@misc{jung25454633,
  author = {Jung, Henry Chan},
  title = {Exact Equilibrium Radius of a Fixed 120-Block Stack at Overhang 96/25: Single-Contact Upper Bound and Fixed-Force Cut Certificate},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25543272}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
