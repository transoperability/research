# A 13-Vertex Halin Graph with Eternal Vertex Cover Ratio 9/7

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25692766](https://doi.org/10.5281/zenodo.25692766) · [All versions: 10.5281/zenodo.25619645](https://doi.org/10.5281/zenodo.25619645) · [Zenodo record](https://zenodo.org/records/25692766)

**Keywords:** eternal vertex cover, Halin graphs, minimum vertex cover, graph guarding games, computer-assisted verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Babu, Ghosal, and Simoes (arXiv:2612.38653v1) proved that every Halin graph satisfies evc(G)≤ (4)/(3)mvc(G) in the all-guards-move eternal vertex cover game (under both guard-multiplicity variants of their Footnote 1) and asked whether this bound can be met, exhibiting a 7-vertex example (Figure 3, p. 15) with ratio 5/4. We exhibit a 13-vertex Halin graph H₁₃ (built from the caterpillar CAT(2, 3, 1, 3)) having a unique minimum vertex cover of size mvc (H₁₃) = 7 and eternal vertex cover number evc (H₁₃) = 9 in both guard variants, raising the known lower bound on sup_(G)evc (G)/mvc (G) over Halin graphs from 5/4 to 9/7. A second, non-isomorphic 13-vertex Halin graph also achieves 9/7. Over all 207 Halin graphs on n ≤ 13 vertices (bundled exact replay), 9/7 is the maximum ratio, attained only at n = 13 by exactly two graphs; the two guard variants agree on every graph in this range, and 4/3 is never attained. A wider run over all 2,523 Halin graphs on n ≤ 16 vertices is reported in the source package but is not part of the bundled replay; n = 18 (the smallest order not excluded by Lemma 7, Proposition 4, and the bundled n ≤ 13 range) was not searched. We also record two short corollaries of Babu, Ghosal, and Simoes’s Lemma 7 and Proposition 4: cubic Halin graphs satisfy evc(G)≤ (6)/(5)mvc(G) (matching the asymptotic lower bound ρ ≥ 6/5, whose extremal family uses unbounded-degree hubs), and no Halin graph whose underlying tree has maximum degree at most 4 achieves ratio 4/3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_halin-evc-nine-sevenths.pdf |  | `813c792e41b39b02abb54b825686cf253d868a825135ffb49a01aa6753a25f2d` | [Zenodo](https://zenodo.org/records/25692766/files/Jung_2026_halin-evc-nine-sevenths.pdf?download=1) |
| halin-evc-nine-sevenths-reproduction-1.0.4.zip |  | `972c057b6eddec9d61a0789ef6723323146ad81025dc86cc2306013bcd4e5ab8` | [Zenodo](https://zenodo.org/records/25692766/files/halin-evc-nine-sevenths-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `halin-evc-nine-sevenths-1.0.1.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `babu_ghosal_simoes_2612_38653_halin_evc_lean4.lean`: `'HalinEternalVertexCover.u13_halin_ladder_structure_verified' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_babu_ghosal_simoes_2612_38653_c99.c` (-O0, -O3): `VERDICT PASS_ALL`
- `check_independent_halin_evc.py` (-ISB, -ISBO): `SUMMARY failed=0`
- `verify_babu_ghosal_simoes_2612_38653.py` (-ISB, -ISBO): `VERDICT PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25692766](https://doi.org/10.5281/zenodo.25692766) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25683354](https://doi.org/10.5281/zenodo.25683354) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25620716](https://doi.org/10.5281/zenodo.25620716) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619922](https://doi.org/10.5281/zenodo.25619922) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25619646](https://doi.org/10.5281/zenodo.25619646) |

## Cite

```bibtex
@misc{jung25619645,
  author = {Jung, Henry Chan},
  title = {A 13-Vertex Halin Graph with Eternal Vertex Cover Ratio 9/7},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25692766}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
