# Exact modality counts for CS4, IS4, and crisp GS4

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25648855](https://doi.org/10.5281/zenodo.25648855) · [All versions: 10.5281/zenodo.24704836](https://doi.org/10.5281/zenodo.24704836) · [Zenodo record](https://zenodo.org/records/25648855) · [한국어](README_KO.md)

**Keywords:** constructive modal logic, intuitionistic modal logic, modality counts, birelational Kripke models, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT, Lean~4

## Abstract

The finite modality fragments in Leonardo Pacheco’s Theorems 6, 11, and 18 have 31 classes for negation and box in CS4, 24 for negation and diamond in IS4, and 35 for negation, box, and diamond in crisp GS4^(c), under equivalence in every model of the birelational CS4 class of and, for IS4 and GS4^(c), of the classes of that also validate ¬◇⊥ (equivalently, their infallible models). Without this condition the identity □¬ = ¬◇ fails (). By the published soundness and strong completeness theorems for these birelational frame classes, all four counts also hold exactly under provable equivalence in the respective Hilbert calculi. Rewriting gives finite lists of representatives, and birelational models on three or four worlds distinguish the words on each list. The Lean 4 kernel checks both bounds for each fragment and confirms the known count of seven for box and diamond in CS4. Pacheco’s reductions give the earlier bounds 42, 42, and 105, respectively, and his positive reductions combined with Parry’s classical separations give seven. The corresponding classifications for further constructive and fuzzy variants beyond these S4 systems remain open. Ordering all words over {¬,□,◇} by length, the three logics first split at length 2 with class counts (11, 10, 10) via the unique pair {□¬,¬◇}, and first separate pairwise at length 3 with class counts (27, 20, 19) (for CS4 restricted to infallible models the count is 25, since there ◇¬□ = ¬□ and □¬◇ = □¬), with the unique GS4^(c) collapse ◇¬¬ = ¬¬◇ relative to IS4, explained by explicit finite models isolating fallibility, forward confluence, downward confluence, and local linearity.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_metaphysica-modalities-is4.pdf](Jung_2026_metaphysica-modalities-is4.pdf) | 186,115 | `2ac8392e555c8bd0c6f5010c401a29d7bd2268032971fcfc020a907a369d0d47` | [Zenodo](https://zenodo.org/records/25648855/files/Jung_2026_metaphysica-modalities-is4.pdf?download=1) |
| metaphysica-modalities-is4-reproduction-1.0.4.zip | 232,846 | `2e3a8f04ed43a4fb0a4678f186801319fe7edc89796d885a0c815b2782e4f3b9` | [Zenodo](https://zenodo.org/records/25648855/files/metaphysica-modalities-is4-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MetaphysicaModalities.lean`: `'gs4c_upper_35' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_lemma15_counterexample.py` (-ISB, -ISBO): `LEMMA15_COUNTEREXAMPLE_OK W=2 bot=0b10 V=0b11 neg_V=0b10 downset=False`
- `check_meta_witnesses.py` (-ISB, -ISBO): `ALL_META_WITNESSES_VERIFIED`
- `check_meta_witnesses_v2.py` (-ISB, -ISBO): `ALL_META_WITNESSES_VERIFIED`
- `check_meta_witnesses_v3.py` (-ISB, -ISBO): `ALL_META_WITNESSES_V3_VERIFIED`
- `verify_first_split_cs4_is4_gs4c.py` (-ISB, -ISBO): `FIRST_SPLIT_PASS le1=(4,4,4,4) le2=(11,11,10,10) le3=(27,25,20,19) nb_collapse=(31,22,22) positive_controls=19/19 negati`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648855](https://doi.org/10.5281/zenodo.25648855) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25551271](https://doi.org/10.5281/zenodo.25551271) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25534393](https://doi.org/10.5281/zenodo.25534393) |

## Cite

```bibtex
@misc{jung24704836,
  author = {Jung, Henry Chan},
  title = {Exact modality counts for CS4, IS4, and crisp GS4},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648855}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
