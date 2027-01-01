# Concentrating relay groups improves availability under uniformly fixed faults

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.4 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25605030](https://doi.org/10.5281/zenodo.25605030) · [All versions: 10.5281/zenodo.25072817](https://doi.org/10.5281/zenodo.25072817) · [Zenodo record](https://zenodo.org/records/25605030)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, reliability allocation, majorization, stochastic ordering, coupling

## Abstract

Three unavailable relays placed uniformly among six hit all three blocks with probability 8/20 for sizes (2, 2, 2) and 4/20 for sizes (1, 1, 4). We prove that moving one relay from a smaller block of size a ≥ 2 to a block at least as large weakly reduces this all-block failure probability. With M relays and c disjoint blocks, the reduction is strict exactly for fault counts c through M − a + 1, and a generating-polynomial identity yields the same optimal block sizes for every fault count, including under common lower and upper bounds. In this revision (Section 4), we extend the static fixed-count comparison to the entire failure history without repair under a uniformly random failure order. For two disjoint blocks of sizes 2 ≤ a ≤ b, an explicit involution coupling moves one relay from the shorter to the longer block so that the number of surviving blocks is never lower at any prefix time. Under this coupling, a strict improvement occurs at some time with probability (b − a + 1)(a + b)/[ab(b + 1)] (5/12 for a = 2, b = 3); across all weakly improving couplings of the two-block problem, the minimum strict-improvement probability equals the total variation distance between the two laws of the first same-block failure run (3/10 for a = 2, b = 3). Finally, under every weakly improving coupling of the two-block problem, the expected duration of the unit survival gain is (a+b+1)[(1)/(a(a+1))-(1)/((b+1)(b+2))] (7/10 for a = 2, b = 3), scaling by (M + 1)/(a + b + 1) when the remaining M − a − b relays are uniformly interleaved.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_relay-block-reliability-fixed-faults.pdf |  | `bd565845deee7aac4329b3de846d4b46bbe1da35f7c1629a7702d09d4e887446` | [Zenodo](https://zenodo.org/records/25605030/files/Jung_2026_relay-block-reliability-fixed-faults.pdf?download=1) |
| relay-block-reliability-fixed-faults-reproduction-1.1.4.zip |  | `57224757a3d5a477d5e7dbbda402a8be128c7fc0986936236cd93fe55a17b5be` | [Zenodo](https://zenodo.org/records/25605030/files/relay-block-reliability-fixed-faults-reproduction-1.1.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_relay_blocks.py` (-ISB, -ISBO): `RELAY_BLOCKS_PASS`
- `verify_run_length.py` (-ISB, -ISBO): `90 pairs; (2,3): 6,3,1; TV=3/10; duration=7/10; RUN_LENGTH_PASS`
- `verify_table1_tv.py` (-ISB, -ISBO): `TABLE1_TV_EXACT_PASS rows=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.4 | 2026-12-25 | [10.5281/zenodo.25605030](https://doi.org/10.5281/zenodo.25605030) |
| 1.1.3 | 2026-12-23 | [10.5281/zenodo.25561585](https://doi.org/10.5281/zenodo.25561585) |
| 1.1.2 | 2026-12-23 | [10.5281/zenodo.25554713](https://doi.org/10.5281/zenodo.25554713) |
| 1.1.1 | 2026-12-23 | [10.5281/zenodo.25547996](https://doi.org/10.5281/zenodo.25547996) |
| 1.1.0 | 2026-12-23 | [10.5281/zenodo.25535463](https://doi.org/10.5281/zenodo.25535463) |

## Cite

```bibtex
@misc{jung25072817,
  author = {Jung, Henry Chan},
  title = {Concentrating relay groups improves availability under uniformly fixed faults},
  year = {2026},
  version = {1.1.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25605030}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
