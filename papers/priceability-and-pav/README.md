# Priceable max-PAV fails Hare and strict Droop core stability at every committee size from nine

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-15 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25236881](https://doi.org/10.5281/zenodo.25236881) · [All versions: 10.5281/zenodo.24779904](https://doi.org/10.5281/zenodo.24779904) · [Zenodo record](https://zenodo.org/records/25236881)

**Keywords:** approval voting, priceability, proportional approval voting, Hare core, Droop core, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every committee size at least nine, a unique proportional approval voting winner can be priceable and still be blocked under both Hare and strict Droop quotas. This concerns the selection rule, not the existence of a stable committee.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| priceability-and-pav-reproduction-1.0.4.zip | 166,888 | `b9bccf7b4b9e95f8c9486539e624b52f5e4b07208f82f6fee1f8263691d83c46` | [Zenodo](https://zenodo.org/records/25236881/files/priceability-and-pav-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_priceability-and-pav.pdf](Jung_2026_priceability-and-pav.pdf) | 136,323 | `040b3aa1cf06ef1cb12390daf5147434bc046d6743bb71e91a260284db7d4e89` | [Zenodo](https://zenodo.org/records/25236881/files/Jung_2026_priceability-and-pav.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PriceableMaxPav.lean`: `'all_k_ge_18_universal_pmp_core_fail' depends on axioms: [propext, Quot.sound]`
- `verify_k9_threshold_and_sec6.py` (-ISB, -ISBO): `VERIFIED_K9_THRESHOLD_AND_SEC6_PASS checks=7 fails=0 k9_window=1498<1512<=1515 k9_rem=19/21 sec6_disjoint_xy=1 sec6_q_lb`
- `verify_priceable_max_pav_20261203.py` (-ISB, -ISBO): `VERIFIED_PRICEABLE_MAX_PAV checks=43 fails=0 k9_n227_gap=1/1362 k9_sup=101/227 k8_farkas=35/35`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-15 | [10.5281/zenodo.25236881](https://doi.org/10.5281/zenodo.25236881) |

## Cite

```bibtex
@misc{jung24779904,
  author = {Jung, Henry Chan},
  title = {Priceable max-PAV fails Hare and strict Droop core stability at every committee size from nine},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25236881}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
