# Maximum periods of single-track Gray codes from complemented cycling register orbits at lengths 18 and 30

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25234866](https://doi.org/10.5281/zenodo.25234866) · [All versions: 10.5281/zenodo.24730430](https://doi.org/10.5281/zenodo.24730430) · [Zenodo record](https://zenodo.org/records/25234866)

**Keywords:** single-track Gray codes, complemented cycling register, orbit enumeration, perfect matchings, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the maximum periods in the complemented cycling register construction at lengths 18 and 30. An explicit list at length 18 and local matchings at length 30 give periods 262,044 and 1,073,740,740. The unrestricted optima remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gray-codes-register-orbits-reproduction-1.0.2.zip | 266,548 | `f1bc414b6c36ff9fc2f4923dc550c0e6a8c84e835a0237fbacf26d099bf68782` | [Zenodo](https://zenodo.org/records/25234866/files/gray-codes-register-orbits-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_gray-codes-register-orbits.pdf](Jung_2026_gray-codes-register-orbits.pdf) | 121,478 | `46e35401918f9c5bfb4f3213c01daa8b4eede833ccfcf2443d248c187b61e5fc` | [Zenodo](https://zenodo.org/records/25234866/files/Jung_2026_gray-codes-register-orbits.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_stgc_20261201.py` (-ISB, -ISBO): `STGC_PASS parity_thm=m3..99 loop_drop=m5..51 baseline=m3(60),m5(1020) ccr_opt_m9=262044 m15_sub=5_verts(1091,3276,3x5456`
- `verify_stgc_m21_and_parity_20261213.py` (-ISB, -ISBO): `STGC_M21_PARITY_VERIFIED: odd_m=3..199(99/99) m21_rfull=52357696365 m21_short_verts=(1,1,9) m21_arcs=(49929,149796,34950`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25234866](https://doi.org/10.5281/zenodo.25234866) |

## Cite

```bibtex
@misc{jung24730430,
  author = {Jung, Henry Chan},
  title = {Maximum periods of single-track Gray codes from complemented cycling register orbits at lengths 18 and 30},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25234866}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
