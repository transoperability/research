# A welfare guarantee of 0.82 for buyer-offering with a reserve on a three-cost parameter cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25230124](https://doi.org/10.5281/zenodo.25230124) · [All versions: 10.5281/zenodo.24795004](https://doi.org/10.5281/zenodo.24795004) · [Zenodo record](https://zenodo.org/records/25230124)

**Keywords:** bilateral trade, buyer-offering, reserve welfare, rational interval bounds, independent draws, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For independent draws and normalized seller costs 0, c and 1 we certify a welfare ratio of at least 0.82 for buyer-offering with a reserve when c and both cumulative probabilities lie between 1/20 and 19/20. The proof uses Bellam’s reserve tests and rational subdivision. It distinguishes certified boundary strips from inconclusive boxes and finite samples.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| buyer-reserve-three-costs-reproduction-1.0.2.zip | 153,983 | `697fc059feb69f6dc61d0dd474165c1c8f1a237a5db653c74504c758d921c700` | [Zenodo](https://zenodo.org/records/25230124/files/buyer-reserve-three-costs-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_buyer-reserve-three-costs.pdf](Jung_2026_buyer-reserve-three-costs.pdf) | 140,065 | `f3278f86858cf115eb07b1e8577990483e6e4012cf26be6065dfc28699319a6c` | [Zenodo](https://zenodo.org/records/25230124/files/Jung_2026_buyer-reserve-three-costs.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BuyerOfferingThreeCost.lean`: `'BuyerOfferingThreeCost.rho3_witness_below_084964' depends on axioms: [propext, Quot.sound]`
- `verify_independence_and_below_1_20.py` (-ISB, -ISBO): `BELOW_ONE_TWENTY_PASS strips_ok=2 leaves_1_25=78 leaves_1_100=435 uncert_1_1000=19 zero_div_at_0=True grid_points=2527 g`
- `verify_3cost_20261204.py` (-ISB, -ISBO): `SUMMARY: leaves=2484 uncert=0 extremal_ok=True PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25230124](https://doi.org/10.5281/zenodo.25230124) |

## Cite

```bibtex
@misc{jung24795004,
  author = {Jung, Henry Chan},
  title = {A welfare guarantee of 0.82 for buyer-offering with a reserve on a three-cost parameter cube},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25230124}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
