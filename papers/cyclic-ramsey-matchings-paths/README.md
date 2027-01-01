# Small cyclic Ramsey numbers for nested matchings and monotone paths

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-23 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25548745](https://doi.org/10.5281/zenodo.25548745) · [All versions: 10.5281/zenodo.24788023](https://doi.org/10.5281/zenodo.24788023) · [Zenodo record](https://zenodo.org/records/25548745)

**Keywords:** cyclic Ramsey numbers, nested matchings, monotone paths, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the nested-matching problem posed by Bašić, Damnjanović, Stevanović and Stošić and listed as Conjecture 4.32 in Kucheriya, Petr and Yan’s Table 1, the cyclic Ramsey numbers for a matching on four vertices against monotone paths on 3, 4, 5, 6, 7 vertices are 4, 5, 6, 7, 8, respectively (and proves R_(cyc)(NM₄, MP_(ℓ)) = ℓ + 1 for every ℓ ≥ 3). For a monotone path on three vertices against nested matchings on 2, 4, 6 vertices, they are 3, 4, 7, respectively (and gives a direct proof of R_(cyc)(NM_(2k), MP₃) = 2k + (k mod 2) for every k ≥ 1, recovering the S₃ case of Kucheriya, Petr and Yan’s Theorem 3.3). Exact enumeration finds an avoiding coloring one vertex below each threshold and excludes every avoiding coloring at the threshold. Lean 4 checks the endpoint criterion for disjoint boundary edges and the arithmetic used in the three-vertex path argument. Kucheriya, Petr and Yan’s Proposition 3.9 gives the conjectured lower bound for every parameter pair. The conjectured upper bound uniformly for k ≥ 3 and ℓ ≥ 4 remains open; the tables of Bašić et al. record values for individual pairs in that range.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cyclic-ramsey-matchings-paths-reproduction-1.0.4.zip | 131,256 | `b09f9f29c9323eaadbbfb57fa06ce5e2d23fa3a695b7756b217b5f9a05ddd529` | [Zenodo](https://zenodo.org/records/25548745/files/cyclic-ramsey-matchings-paths-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_cyclic-ramsey-matchings-paths.pdf](Jung_2026_cyclic-ramsey-matchings-paths.pdf) | 112,316 | `234a64e16b46090f6bac37806000c4931bac33e7ea7257583db542f461e82f45` | [Zenodo](https://zenodo.org/records/25548745/files/Jung_2026_cyclic-ramsey-matchings-paths.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CyclicRamseyNmMp.lean`: `'CyclicRamsey.nm4_boundary_disjoint_check' depends on axioms: [propext, Quot.sound]`
- `verify_cyclic_ramsey_nm_mp_20261203.py` (-ISB, -ISBO): `VERIFIED_MATHEMATICA_CYCLIC_RAMSEY_NM_MP checks=182 fails=0 k2_l3_6=4_5_6_7 l3_k1_3=3_4_7`
- `verify_cyclic_ramsey_nm_mp_v2.py` (-ISB, -ISBO): `VERIFIED_MATHEMATICA_CYCLIC_RAMSEY_NM_MP_V2 checks=74 fails=0 star_subsets_N4_12=153 k2_l3_7=4_5_6_7_8 l3_k1_3=3_4_7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25548745](https://doi.org/10.5281/zenodo.25548745) |
| 1.0.3 | 2026-12-17 | [10.5281/zenodo.25311857](https://doi.org/10.5281/zenodo.25311857) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25236824](https://doi.org/10.5281/zenodo.25236824) |

## Cite

```bibtex
@misc{jung24788023,
  author = {Jung, Henry Chan},
  title = {Small cyclic Ramsey numbers for nested matchings and monotone paths},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548745}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
