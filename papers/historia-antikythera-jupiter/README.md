# Unconditional uniqueness of the Jupiter period relation (315,344) in the Antikythera four-gear model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-16 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25243046](https://doi.org/10.5281/zenodo.25243046) · [All versions: 10.5281/zenodo.24705161](https://doi.org/10.5281/zenodo.24705161) · [Zenodo record](https://zenodo.org/records/25243046) · [한국어](README_KO.md)

**Keywords:** Antikythera Mechanism, Jupiter, period relations, epicyclic gearing, Diophantine equations, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Freeth et al. proposed the Babylonian Jupiter relation (315, 344) for the Antikythera Mechanism and excluded two rival relations at fixed counts 77 and 56 below 1,600 cycles and years [1, Supplementary Dis- cussion S3, §3.4 and Table S6]. Earlier work extended those exclusions to all positive fixed counts below 100 and showed that (315, 344) is unique among 42 reduced pairs below 5,000, leaving the range 5,000 to 9,801 and looser error bounds open. Here we remove the 5,000 search cap entirely by enumerating directly from the allowable four-gear products fs/(ab) with 12 ≤f, s, a, b ≤99 over the 11 fixed counts f common to Saturn (427, 442) and Mars (133, 284) and the 46 pairs (f, a) sharing a Mars year count a. Every realizable reduced pair satisfies Π, Y ≤9,801 and prime factors below 100 automatically; the 356,224 tuples yield 36,039 distinct reduced ratios. At p = 1.092066 years, (315, 344) has annual error E1 = 3,160/3,822,231 ≈0.000827◦/yr and matches Mars at all 11 com- mon fixed

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| historia-antikythera-jupiter-reproduction-1.0.3.zip | 188,484 | `a5ed7aa798650bdd20ba33a58589fa7b8314a98ce3f435f668b65243489ff6b8` | [Zenodo](https://zenodo.org/records/25243046/files/historia-antikythera-jupiter-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_historia-antikythera-jupiter.pdf](Jung_2026_historia-antikythera-jupiter.pdf) | 154,887 | `c0082037e8a90309b40cb5b80cc012d905b457bd886004f3d1f137de027f356e` | [Zenodo](https://zenodo.org/records/25243046/files/Jung_2026_historia-antikythera-jupiter.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AntikytheraC2_kernel.lean`: `'AntikytheraC2.jupiter_winner_shares_at_all_common_gears' does not depend on any axioms`
- `AntikytheraJupiterUnique.lean`: `'freeth_315_344_witness_gf56' does not depend on any axioms`
- `verify_gear_product_uniqueness.py` (-ISB, -ISBO): `ALL_VERIFIED common_gf=11 fa_pairs=46 tuples=356224 distinct_ratios=36039 rank1=315/344:3160/3822231 rank2=6111/6674:769`
- `verify_historia_antikythera_v1.py` (-ISB, -ISBO): `ALL_VERIFIED tables_s5s6=17+17+14+15+19 cands_lt5000=42 unique_shared_mars=(315,344) common_gf=11`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25243046](https://doi.org/10.5281/zenodo.25243046) |

## Cite

```bibtex
@misc{jung24705161,
  author = {Jung, Henry Chan},
  title = {Unconditional uniqueness of the Jupiter period relation (315,344) in the Antikythera four-gear model},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25243046}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
