# Sharp branch and trunk bounds for fault-tolerant test covers on upstream trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-16 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25245459](https://doi.org/10.5281/zenodo.25245459) · [All versions: 10.5281/zenodo.24705154](https://doi.org/10.5281/zenodo.24705154) · [Zenodo record](https://zenodo.org/records/25245459) · [한국어](README_KO.md)

**Keywords:** test cover, laminar families, sensor placement, Hamming distance, river networks, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the sensor placement problem under erroneous readings posed by Sela Perelman, Abbas, Koutsoukos and Amin, the minimum number of upstream measurements on k ≥ 2 disjoint candidate branches with sufficient capacity is D + (k − 2)⌈D/2⌉ for separation at Hamming distance D, and D + (k − 1)⌈D/2⌉ for joint detection and separation with a shared trunk. When n ≥ 2 independent bundles have heterogeneous integer capacities 0 ≤ c₁ ≤ ⋯ ≤ c_(n), pairwise separation is feasible if and only if c₁ + c₂ ≥ D, with exact minimum a + (n − 1)(D − a) for a = min (c₁, ⌊D/2⌋), and a shared trunk acts as an (k + 1)-th bundle under joint detection and separation; an exhaustive pure-integer check confirms this closed form across all 1, 676 sorted vectors for n = 2, …, 5 and D = 1, …, 6. The two lightest branches give the bounds, and cancellation along common paths gives a weighted placement recurrence using O(nD²) operations on an n-vertex tree. The Lean 4 kernel checks the unconstrained count inequalities, and the recurrence matched HiGHS in 4, 320 exhaustive labelled-tree cases and 40 weighted cases. We use the Hamming criterion of Abbas, Sela Perelman, Amin and Koutsoukos. At distance three, two placements attain 17 measurements on the balanced 15-vertex tree, and two specified cross-basin tests give a binary minimum of eight on a four-leaf tree. The complexity of placement for simultaneous sources with a fixed number of prescribed cross-basin tests is not settled here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gaia-laminar-fault-test-cover-reproduction-1.0.2.zip | 180,464 | `9361b46a377f0b44da60f380c2390152f62923bb10e15aa19c5118dd58cb0c28` | [Zenodo](https://zenodo.org/records/25245459/files/gaia-laminar-fault-test-cover-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_gaia-laminar-fault-test-cover.pdf](Jung_2026_gaia-laminar-fault-test-cover.pdf) | 152,644 | `29b92bdb1f5ef6b75d51a27933e7dbbcda56ca6d01edf0cf0bf15c9dee3abdfc` | [Zenodo](https://zenodo.org/records/25245459/files/Jung_2026_gaia-laminar-fault-test-cover.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LaminarFaultTestCover.lean`: `'LaminarFaultTestCover.river15_d3_extremal_witness' depends on axioms: [propext, Quot.sound]`
- `verify_capacitated_star.py` (-IB, -IBO): `CAPACITATED_STAR_PASS total_vectors=1676 feasible=413 infeasible=1263 joint_trunk_checks=806 ex_1_4_4_D4=7`
- `verify_gaia_laminar_v1.py` (-IB, -IBO): `GAIA_LAMINAR_VERIFIED exhaustive=4320 weighted=40 river_bins=12 p2=48 canal_opt=8 thmc_trees=145 thmc_combos=3439`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25245459](https://doi.org/10.5281/zenodo.25245459) |

## Cite

```bibtex
@misc{jung24705154,
  author = {Jung, Henry Chan},
  title = {Sharp branch and trunk bounds for fault-tolerant test covers on upstream trees},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25245459}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
