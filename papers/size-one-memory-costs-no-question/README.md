# Size-one memory costs no question in fourteen Mastermind games without repeated colours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25535039](https://doi.org/10.5281/zenodo.25535039) · [All versions: 10.5281/zenodo.24988948](https://doi.org/10.5281/zenodo.24988948) · [Zenodo record](https://zenodo.org/records/25535039) · [한국어](README_KO.md)

**Keywords:** Mastermind, Bulls and Cows, AB game, black-peg Mastermind, permutation game, size-one memory, SAT, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT, Lean~4

## Abstract

Jäger and Peczarski (2015, Theorems 1 and 2) showed that a Mastermind codebreaker who remembers only its last question and answer needs no more questions than one with unlimited memory, for original Mastermind with two pegs and black-peg Mastermind with two or three pegs, and asked for a pair (p, c) where forgetting costs a question. All their games allow repeated colours. We study AB games, in which the secret and every question use p distinct colours out of c. In fourteen games of Bulls and Cows, black-peg AB Mastermind and the permutation game, with 6 to 120 codes, the size-one optimum equals the unlimited optimum, with values from 3 to 6. For thirteen of these games, two separately written minimax programs give the unlimited optima and each size-one strategy is found by a SAT solver and replayed against every secret; for the fourteenth, the permutation game with five colours (120 codes), an explicit 163-entry size-one strategy table and an exhaustive decision-tree lower bound establish s = u = 6. For two-peg black-peg AB Mastermind, a rule reading only the last question and answer wins within c questions and asks only legal two-colour questions for every c ≥ 3, proved in Lean 4 under the question count of (s ≤ c for all c ≥ 3). Combined with u = c from Jäger and Peczarski, this yields s = u = c for every c ≥ 3 (the adversary lower bound u ≥ c is also re-proved and formalised in Lean only in its counting step).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_size-one-memory-costs-no-question.pdf |  | `03e3b5450076f910163958cade8e0e0a25c325f5f32d3aabc5b47610e64329b6` | [Zenodo](https://zenodo.org/records/25535039/files/Jung_2026_size-one-memory-costs-no-question.pdf?download=1) |
| size-one-memory-costs-no-question-reproduction-1.0.1.zip |  | `aeaf433429ecb5a6daf19545abd420ba0897bb73f84ac5a464a5cd555b02f1d3` | [Zenodo](https://zenodo.org/records/25535039/files/size-one-memory-costs-no-question-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean_scope_V12.md`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PeczarskiV12AB2cTheorem.lean`: `'PeczarskiV12AB2cTheorem.legal_questions' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_independent_minimax.py` (-ISB, -ISBO): `INDEPENDENT_MINIMAX_PASS reference_cells=17/17 perm55=(120,opt=6) ab2_bw_bp_2_7=6/6 stateless_bp_3_15=13/13 negative_con`
- `verify_perm55.py` (-ISB, -ISBO): `PERM55_PASS entries=163 secrets=120 depth_hist=[(1, 1), (2, 1), (3, 5), (4, 19), (5, 70), (6, 24)] lower_4=[(0, 44, Fals`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25535039](https://doi.org/10.5281/zenodo.25535039) |

## Cite

```bibtex
@misc{jung24988948,
  author = {Jung, Henry Chan},
  title = {Size-one memory costs no question in fourteen Mastermind games without repeated colours},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25535039}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
