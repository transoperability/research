# Decomposing Experimental-Structure Stratification Bias in AlphaFold pLDDT Missense-Variant Discrimination

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25378747](https://doi.org/10.5281/zenodo.25378747) · [All versions: 10.5281/zenodo.25378746](https://doi.org/10.5281/zenodo.25378746) · [Zenodo record](https://zenodo.org/records/25378747)

**Keywords:** AlphaFold, pLDDT, missense variants, stratification bias, PDB coverage, AUROC decomposition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Per-residue structural confidence (pLDDT) from AlphaFold is frequently repurposed as an unsupervised feature for distinguishing pathogenic from benign missense variants in clinical benchmarks. Using an exact, tie-safe orthogonal decomposition of within-gene Mann–Whitney excess above random (0.50), we quantify how much of this discrimination arises within versus across experimental Protein Data Bank (PDB) coverage strata. Across 74 disjoint human disease genes comprising 11,854 ClinVar/gnomAD missense variants (8,406 pathogenic or likely pathogenic; 3,448 benign or likely benign) and 455,732 unique within-gene pathogenic–benign comparison pairs (equivalently, 911,464 doubled tie-safe Mann–Whitney half-units), exactly 74.75% (53,849/72,043 = 215,396/288,172) of pLDDT’s total excess above random originates from between-stratum comparisons pairing one variant inside an experimentally resolved PDB structure against one outside. When both variants lie inside experimentally resolved PDB regions (1 × 1), pLDDT falls from 0.8162 overall to 0.6396, and drops below random (0.4400–0.4923) in three of six blind out-of-cohort protein families (cation channels, P-type ATPases, and SF2 helicases). On anti-aligned pairs (0 × 1, pathogenic outside PDB versus benign inside PDB), pLDDT inverts to 0.1548. In contrast, a zero-parameter, allele-frequency-blind biophysical score (BuriedB62) evaluated without retraining on nine blind human P-type ATPases (1,099 variants, 29,754 unique pairs) derives 78.53% (18,978/24,167) of its excess within coverage strata and remains above random on anti-aligned 0 × 1 pairs (0.6449 versus 0.3125 for pLDDT). All numerical claims are verified using pure-integer, float-free Python checkers run in dual execution modes alongside ISO C99 and axiom-free Lean 4 formalizations of the algebraic decomposition.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| decomposing-experimental-structure-stratification-bias-alphafold-reproduction-1.0.0.zip | 462,546 | `06ab9cbec92a833c84090678268c644c29b7562ae988e0bab28ea2a8c38b03b2` | [Zenodo](https://zenodo.org/records/25378747/files/decomposing-experimental-structure-stratification-bias-alphafold-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_decomposing-experimental-structure-stratification-bias-alphafold.pdf](Jung_2026_decomposing-experimental-structure-stratification-bias-alphafold.pdf) | 186,134 | `0891ee3808ccf4c7bfca853dc60032c6d5b69135dfd2337da8e0512afc972945` | [Zenodo](https://zenodo.org/records/25378747/files/Jung_2026_decomposing-experimental-structure-stratification-bias-alphafold.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PlddtStratumDecomposition.lean`: `'PlddtStratumDecomposition.exact_74gene_and_study25_collider_certificates' does not depend on any axioms`
- `Vita38Blind74GeneOOCAudit.lean`: `'Vita38Blind74GeneOOCAudit.study25_blind_zero_fit_replication' does not depend on any axioms`
- `Vita38ColliderDecompositionAddendum.lean`: `'Vita38ColliderDecompositionAddendum.exact_74gene_and_study25_collider_certificates' does not depend on any axioms`
- `verify_plddt_stratum_decomposition.py` (-ISB, -ISBO): `PLDDT_STRATUM_DECOMP_STATUS=PASS checks=27 all74_pairs=455732 plddt_between_share=53849/72043 s25_bb_within_share=18978/`
- `verify_vita38_5zero_portable.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS checks=5_5 failures=0`
- `verify_vita38_collider_decomp_addendum_5zero.py` (-ISB, -ISBO): `VITA38_COLLIDER_DECOMP_STATUS=PASS checks=27 all74_pairs=455732 plddt_between_share=53849/72043 s25_bb_within_share=1897`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25378747](https://doi.org/10.5281/zenodo.25378747) |

## Cite

```bibtex
@misc{jung25378746,
  author = {Jung, Henry Chan},
  title = {Decomposing Experimental-Structure Stratification Bias in AlphaFold pLDDT Missense-Variant Discrimination},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25378747}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
