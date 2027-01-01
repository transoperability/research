# Perfectly balanced partitions at orders (30), (105) and (385)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-25 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25631801](https://doi.org/10.5281/zenodo.25631801) · [All versions: 10.5281/zenodo.24748747](https://doi.org/10.5281/zenodo.24748747) · [Zenodo record](https://zenodo.org/records/25631801)

**Keywords:** perfectly balanced sets, cyclic groups, tilings, cyclotomic polynomials, discrete Fourier transform, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lascabettes, Ali, Popoff and Andreatta give a perfectly balanced partition of the cyclic group of order 105 with part sizes 29, 37, 39 in Section 6, Figure 8 of their study of duality at order 2pq. Three fibre matrices recover those sizes and, with different coordinate blocks, give a partition at order 385 with sizes 119,139,127. Two decompositions of the same half give a four-part partition at order 30 with sizes 9, 6, 8, 7. Integer enumeration with specified matrix filters gives 180 matrices, 24 tiling triples, zero tiling pairs and 216 choices of a triple and block-size vectors with the published size pattern. Exact monic cyclotomic division checks balance for the displayed partitions, cube-root phase identities across all 24 triples at all 68 frequencies 1 ≤ k ≤ 104 with 3 ∤ k and 35 ∤ k (1,632 checks), and a non-filtered rank-one counterexample. Pure-integer enumeration establishes 27 distinct part sizes in [14, 49] across the 180 matrices and 13 distinct sizes in [27, 43] across the 72 triple matrices, as well as minimality of the order-105 seed parts. Lifting in increasing prime order extends to every product p₁p₂p₃ of three distinct odd primes, witnessed at order 165 with sizes (47, 57, 61), and T_(MPB)(6p) = 4 holds for every prime p ≥ 5. For products of three distinct primes at least 5, we leave the enumeration and Fourier analysis of three-part tilings by nonperiodic minimal perfectly balanced sets outside the lifted rank-one family as questions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_perfectly-balanced-partitions.pdf](Jung_2026_perfectly-balanced-partitions.pdf) | 143,655 | `3912aed475799ea6237edbd09f10c47ad65ef0e156ae0e85dd66a19f67d2ac0d` | [Zenodo](https://zenodo.org/records/25631801/files/Jung_2026_perfectly-balanced-partitions.pdf?download=1) |
| perfectly-balanced-partitions-reproduction-1.0.6.zip | 170,538 | `4936e460704168b0c77932c8d32dad2a0e295ca762928c7b415a2758ff5e2892` | [Zenodo](https://zenodo.org/records/25631801/files/perfectly-balanced-partitions-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_perfect_balance_3pq_20261202.py` (-ISB, -ISBO): `PB3PQ_PASS checks=7 fails=0 min_mats=180 triples=24 w29_37_39=216 z385=True ref_wit=3 cex=4`
- `verify_perfect_balance_3pq_v2.py` (-ISB, -ISBO): `PB3PQ_V2_PASS checks=9 fails=0 sizes180=27 sizes72=13 phase_freqs=1632 seed_slices=7/3/5 z165=47/57/61`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-25 | [10.5281/zenodo.25631801](https://doi.org/10.5281/zenodo.25631801) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25621818](https://doi.org/10.5281/zenodo.25621818) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25615093](https://doi.org/10.5281/zenodo.25615093) |
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25235117](https://doi.org/10.5281/zenodo.25235117) |

## Cite

```bibtex
@misc{jung24748747,
  author = {Jung, Henry Chan},
  title = {Perfectly balanced partitions at orders (30), (105) and (385)},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25631801}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
