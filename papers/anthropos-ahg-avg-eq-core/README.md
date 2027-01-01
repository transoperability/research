# Empty strict and ordinary cores on friendship cycles under average equal treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-27 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25661459](https://doi.org/10.5281/zenodo.25661459) · [All versions: 10.5281/zenodo.24763403](https://doi.org/10.5281/zenodo.24763403) · [Zenodo record](https://zenodo.org/records/25661459) · [한국어](README_KO.md)

**Keywords:** altruistic hedonic games, core stability, strict core, friendship graphs, cycle graphs, 2-regular graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Rothe and Schlotter leave the complexity of deciding core and strict-core existence unclassified in every altruistic model (Section 4 of). On friendship cycles the existence question itself is settled here: in the average-based equal-treatment altruistic hedonic game, the nine-vertex cycle has an empty strict core and exactly 10 core-stable partitions, while the ten-vertex cycle has an empty ordinary core. Splitting each block into its connected components weakly improves every player’s utility, so it suffices to block partitions into connected arcs. Lean 4 checks the component dominance and the arc tests on C₉ and C₁₀, and exact rational enumeration checks the cycle counts. Furthermore, an explicit residue-class construction of consecutive arcs of sizes 4, 5, and 3 proves that every cycle C_(n) with n ≥ 11 has a nonempty strict core, and component-wise analysis extends this to all 2-regular friendship graphs: across all 2-regular graphs, the strict core is empty if and only if G ≅ C₉ or G ≅ C₁₀, and the ordinary core is empty if and only if G ≅ C₁₀. Adding isolated vertices exhibits non-monotonicity: C₉ ⊔ K₁ and C₁₀ ⊔ 2K₁ have nonempty strict cores, whereas C₁₀ ⊔ K₁ has an empty strict core and a nonempty ordinary core (exactly six partitions). Adding any single chord to C₉ or C₁₀ also restores a nonempty strict core. Together with the eight-vertex census replayed here and the census of orders three through seven in, nine is the minimum order of an empty strict core. Whether an empty ordinary core occurs on nine vertices (outside C₉) remains open here. Keywords: altruistic hedonic games, core stability, strict core, friendship graphs, cycle graphs, 2-regular graphs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| anthropos-ahg-avg-eq-core-reproduction-1.0.8.zip |  | `e4b4a80f2fe2e08341ee9341eb8000637f71f480b7fe2fdb0d13e5426d73ba8e` | [Zenodo](https://zenodo.org/records/25661459/files/anthropos-ahg-avg-eq-core-reproduction-1.0.8.zip?download=1) |
| Jung_2026_anthropos-ahg-avg-eq-core.pdf |  | `cc39df7769236773e62461a52f2cb252a56b5b0f0f3a582f3344727aa8bd6eb6` | [Zenodo](https://zenodo.org/records/25661459/files/Jung_2026_anthropos-ahg-avg-eq-core.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AhgAvgEqCycles.lean`: `'AhgAvgEqCycles.c11_4plus4plus3_no_short_arc_weak_block' depends on axioms: [propext]`
- `verify_2regular_and_chorded_20261214.py` (-ISB, -ISBO): `TWO_REGULAR_CHORDED_PASS comp_checks=728 c10_k1_sc=0 c10_k1_oc=6 c10_k1_oc_masks=16 chorded_witnesses=7/7 negative_contr`
- `verify_ahg_avg_eq_core.py` (-ISB, -ISBO): `AHG_AVG_EQ_VERIFIED c9_parts=21147_core10_sc0 c10_parts=115975_core0 n8_graphs=12346_all6_pass positive_controls=5/5 neg`
- `verify_all_cycles_strict_core.py` (-ISB, -ISBO): `ALL_CYCLES_STRICT_CORE_VERIFIED sym_checks=14 exhaustive_small=10 connected_n11_40=30 negative_controls=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25661459](https://doi.org/10.5281/zenodo.25661459) |
| 1.0.7 | 2026-12-26 | [10.5281/zenodo.25642882](https://doi.org/10.5281/zenodo.25642882) |
| 1.0.6 | 2026-12-26 | [10.5281/zenodo.25638731](https://doi.org/10.5281/zenodo.25638731) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25549259](https://doi.org/10.5281/zenodo.25549259) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25538548](https://doi.org/10.5281/zenodo.25538548) |

## Cite

```bibtex
@misc{jung24763403,
  author = {Jung, Henry Chan},
  title = {Empty strict and ordinary cores on friendship cycles under average equal treatment},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25661459}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
