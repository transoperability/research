# Four sensors suffice and are necessary for two-pattern definite-entry colorability on Hanoi

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-19 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25394244](https://doi.org/10.5281/zenodo.25394244) · [All versions: 10.5281/zenodo.24706029](https://doi.org/10.5281/zenodo.24706029) · [Zenodo record](https://zenodo.org/records/25394244) · [한국어](README_KO.md)

**Keywords:** water distribution networks, sensor placement, strong structural observability, definite-entry colorability, spanning-tree enumeration, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The archived 66-state Hanoi input hanoi-3.inp requires exactly four sensors under the two-pattern definite-entry colorability test; the Hanoi row of van Gemert, Breschi, Yntema, Keesman and Lazar reports six, and the two instances share the state count but we have not matched their typed supports. A cycle obstruction forces three flow measurements, and head propagation requires a head measurement. Direct propagation checks a placement of size four. For the archived endpoint multigraphs the exact minimum is m − n + 2c, where m, n, c count links, heads and components. The inputs are connected and loopless, with minima 4 (Hanoi), 23 (AnyTown), 24 (Net3), 54 (D-Town) and 126 (L-Town). A placement of minimum size m − n + 2c passes the two-pattern definite-entry test if and only if, in every connected component, the unmeasured links form a spanning tree and exactly one head is measured. With distinguishable link coordinates, the exact number of minimum passing placements is _r=1^c|V(C_r)|(C_r), where isolated heads contribute factor 1 and parallel links are counted with multiplicity in the multigraph Laplacian; independent exact matrix-tree determinants yield 33,536 minimal placements on Hanoi and 14,775,793,650 on AnyTown (where three parallel pumps form a cut-set multiplying τ by three), along with exact counts for Net3, D-Town and L-Town. This enumeration is restricted to the two-pattern definite-entry test and does not generalize to other observability models: for the full-rank rule on archived Hanoi the exact minimum is five, and all 33,536 minimum definite-entry placements fail.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| gaia-wdn-observability-reproduction-1.0.4.zip | 436,994 | `f129518d28e85e312176f73ccdc1f15f28c15a7f02364e338f127b81a60f10fb` | [Zenodo](https://zenodo.org/records/25394244/files/gaia-wdn-observability-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_gaia-wdn-observability.pdf](Jung_2026_gaia-wdn-observability.pdf) | 176,553 | `988fb400c436d6fbb8d0b4ae5707721b6ad5372e816e2332f794ffb3f1744b0f` | [Zenodo](https://zenodo.org/records/25394244/files/Jung_2026_gaia-wdn-observability.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AnyTownBTree.lean`: `'mb_slice_0' depends on axioms: [propext]`
- `DTownBTree.lean`: `'mb_slice_0' depends on axioms: [propext]`
- `HanoiBTree.lean`: `'mb_slice_0' depends on axioms: [propext]`
- `LTownFast.lean`: `'mb_slice_0' depends on axioms: [propext]`
- `Net3BTree.lean`: `'mb_slice_0' depends on axioms: [propext]`
- `check_gaia_witnesses_v2.py` (-ISB, -ISBO): `WITNESS_OK LTown k=126 N=1694 M=True Mbar=True`
- `verify_min_placement_count.py` (-ISB, -ISBO): `ALL_MIN_PLACEMENT_COUNTS_VERIFIED`
- `verify_wdn_exact.py` (-ISB, -ISBO): `SUPPORTS LTown: 1694 rows per pattern, zero white states in both`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-19 | [10.5281/zenodo.25394244](https://doi.org/10.5281/zenodo.25394244) |

## Cite

```bibtex
@misc{jung24706029,
  author = {Jung, Henry Chan},
  title = {Four sensors suffice and are necessary for two-pattern definite-entry colorability on Hanoi},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25394244}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
