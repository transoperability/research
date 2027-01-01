# A peak-pit Condorcet domain with 492 orders and the five-alternative abundance census

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25733129](https://doi.org/10.5281/zenodo.25733129) · [All versions: 10.5281/zenodo.24705128](https://doi.org/10.5281/zenodo.24705128) · [Zenodo record](https://zenodo.org/records/25733129) · [한국어](README_KO.md)

**Keywords:** Condorcet domains, peak-pit rules, local diversity, abundance, projection gaps, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Karpov, Markström, Riis and Zhou ask for the maximum size h(9) of a peak-pit Condorcet domain on nine alternatives. An explicit domain D_(R₉)([9]) has 492 orders, attains projection minima of 8 on four alternatives and 16 on five, and exhibits zero projection gaps across all 465 subsets of sizes 3 ≤ k ≤ 8: every subset projection equals its inherited-rule domain. Under the (5, 16)-abundance upper bound reported by Karpov et al., 492 is optimal among (5, 16)-abundant domains; any nine-alternative peak-pit domain with 493 or more orders must therefore possess a five-alternative projection of size at most 15. A complete census of the 6,998,400 extensions of the 150 four-alternative assignments permitting at least 8 orders—which exhausts the candidates among all 6¹⁰ labelled five-alternative assignments—finds exactly 15,720 whose inherited rules permit at least 8 orders on each four-element subset, and every one of them permits at least 16 full orders. Cross-tabulating these 15,720 assignments by actual four-element projections separates them into 6,840 genuinely (4, 8)-abundant assignments—every one of which has zero four-element projection gaps and minimum four-element projection exactly 8 (so (4, 9)-abundance is impossible on five alternatives)—and 8,880 assignments whose projections drop below 8. In particular, all 1,080 assignments of size at least 19 are (4, 8)-abundant, whereas size 18 has 2,640 exceptions. Consequently, the boundary between the 492-order construction and any hypothetical domain of size at least 493 splits into two distinct mechanisms for a thin five-element projection: rule-level thinness (|D_(R)(S)| ≤ 15, which forces a four-subset of size at most 7) versus pure projection drop (|π_(S)(D)| ≤ 15 < 16 ≤ |D_(R)(S)|, witnessed already on six alternatives with |D_(R)([5])| = 20 and |π_([5])(D)| = 2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ethos-lex-condorcet-h9.pdf |  | `1d4ff203a6dc980684178ecb14252d3565da1769132032459d50132891f6fda8` | [Zenodo](https://zenodo.org/records/25733129/files/Jung_2026_ethos-lex-condorcet-h9.pdf?download=1) |
| ethos-lex-condorcet-h9-reproduction-1.0.4.zip |  | `37e404d5c0cfc5d6acffee0ffc6c34ab20dfd1ad970eeacea65670af73046ffa` | [Zenodo](https://zenodo.org/records/25733129/files/ethos-lex-condorcet-h9-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `branch_h9.c` (-O0, -O3): `EXACT k=4(sz=9)->k=5 (46656 exts): sz<=15=46116 (with all4>=8: 0), sz=16..19=536, sz=20=4`
- `cd_h9.c`: `compiled, no output`
- `pilot_nonabundant_h9.c` (-O0, -O3): `BEST_NON516:505255055455000044450055000005250402044250411104402044450451304425321333235134420442`
- `pilot_scale_h9.c` (-O0, -O3): `  ALL-4-SUBSETS >= 8: total=15720 -> sz5<=15: 0, sz5>=16: 15720`
- `sa_h9.c`: `compiled, no output`
- `verify_condorcet_h9.py` (-ISB, -ISBO): `ALL CONDORCET H9 VERIFICATION CHECKS PASS (0 FAIL)`
- `verify_projection_census_h9.py` (-ISB, -ISBO): `ALL PROJECTION AND FIVE-ALTERNATIVE CENSUS CHECKS PASS (0 FAIL)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25733129](https://doi.org/10.5281/zenodo.25733129) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643358](https://doi.org/10.5281/zenodo.25643358) |

## Cite

```bibtex
@misc{jung24705128,
  author = {Jung, Henry Chan},
  title = {A peak-pit Condorcet domain with 492 orders and the five-alternative abundance census},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25733129}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
