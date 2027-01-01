# Exact counts of static Janggi configurations with captures and facing kings

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-11 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25079291](https://doi.org/10.5281/zenodo.25079291) · [All versions: 10.5281/zenodo.25019323](https://doi.org/10.5281/zenodo.25019323) · [Zenodo record](https://zenodo.org/records/25079291)

**Keywords:** Janggi, Korean chess, state-space complexity, combinatorial enumeration, exact counting, endgame graph, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Donghwi Park evaluated the state space of Korean chess (Janggi) by a staged placement count and printed the result, a 45-digit integer, at the end of Section III of. We count static placements on the 90 intersections under explicitly stated placement rules, with any pieces other than the two kings allowed to be absent. For each of the 324 capture signatures of guards and pawns, a five-region multinomial formula agrees with a dynamic program over the intersections; with no guard or pawn captured, kings, guards and pawns have 1,457,601,002,568,716,544 placements. Allowing any subset of the 16 major pieces gives N_(full)≈ 2.8701× 10^(45) configurations, 3.581970 times the capture-free count N_(32)≈ 8.0127× 10^(44); both are given as exact integers. Facing kings occur in 2.4638% of all configurations and in 2.1117% of capture-free ones. In the endgame of two kings and one chariot without facing kings, the 8,676 legal states with a side to move split into two mirror sets of 4,257 states, each closed under play, and 162 screened-check states with no predecessor inside the endgame. One standard-library Python program computes every value in exact arithmetic. How Park's placement rules differ from ours remains open.
Version note. Clarified the public verification labels and matched them to the reproducibility record. Refined the typography. The mathematical results are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_informatica-janggi-exact-state-space.pdf](Jung_2026_informatica-janggi-exact-state-space.pdf) | 119,765 | `md5:cfe0c4ab7d29ec68f871f0e78fbf01af` | [Zenodo](https://zenodo.org/records/25079291/files/Jung_2026_informatica-janggi-exact-state-space.pdf?download=1) |
| informatica-janggi-exact-state-space-1.0.1.zip | 142,773 | `md5:0ede0386f3805b9938a1e4024891bc36` | [Zenodo](https://zenodo.org/records/25079291/files/informatica-janggi-exact-state-space-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-11 | [10.5281/zenodo.25079291](https://doi.org/10.5281/zenodo.25079291) |
| 1.0.0 | 2026-12-10 | [10.5281/zenodo.25019324](https://doi.org/10.5281/zenodo.25019324) |

## Cite

```bibtex
@misc{jung25019323,
  author = {Jung, Henry Chan},
  title = {Exact counts of static Janggi configurations with captures and facing kings},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25079291}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
