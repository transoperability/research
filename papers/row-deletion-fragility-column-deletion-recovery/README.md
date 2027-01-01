# Row-Deletion Fragility and Column-Deletion Recovery in Roux Binary Covering Arrays of Strength Three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25827489](https://doi.org/10.5281/zenodo.25827489) · [All versions: 10.5281/zenodo.25313491](https://doi.org/10.5281/zenodo.25313491) · [Zenodo record](https://zenodo.org/records/25827489)

**Keywords:** covering arrays, Roux construction, row-deletion fragility, column-deletion recovery, Hall expansion, hitting set, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate the structural sensitivity of thirty-row and twenty-nine-row binary covering arrays of strength three under single-row deletion and minimal column-deletion recovery. Rather than testing whether a strength-three covering array admits an additional column, we ask: if one row r is deleted from CA(N; 3, k, 2), what is the exact minimum number δ(r) of columns that must be removed so that the remaining N − 1 rows still form a CA(N − 1; 3, k − δ(r), 2)? For the 29-row array C_(29, 64) = R(M₂₁, M₂) on 64 columns obtained from the classical Roux doubling construction, we prove a sharp dichotomy between its 21 upper rows and its 8 lower rows. Every critical triple uniquely covered by any lower row r ∈ {21, …, 28} is localized entirely to twin-pair triples {j, j + 32, ℓ}. Using an exact Hall-expansion bound on the resulting twin-failure graph G_(r) (which has 58 or 60 conflict edges and independence number α(G_(r)) ∈ {14, 15}), we prove that δ(r) = 32 for every r ∈ {21, …, 28}, forcing an exact 50% width collapse from 64 to 32 columns. In contrast, upper rows r ∈ {9, …, 20} have nearly twice as many critical triples (416 to 478 versus 232 or 240), yet constructive hitting sets restore strength-three coverage while deleting at most 20 to 22 columns; explicit 28-column deletion sets also certify δ(r) ≤ 28 < 32 for every remaining upper row r ∈ {0, …, 8}. Extending this analysis to the 30-row 65-column and 66-column arrays A₆₅ and A₆₆, we show that deleting the added row r = 29 costs δ(29) = 1 and δ(29) = 2, respectively, whereas deleting any lower row r ∈ {21, …, 28} still caps surviving twin pairs at ≤ 15 even with the thirtieth row present. All structural premises, counts, and exact bounds are confirmed by a deterministic pure-integer verifier with a negative control mode; the twin-localization lemma and the Hall bound are proved analytically.

Open question. Exact upper-row recovery costs. Proposition (in the paper) establishes δ_(C_(29, 64))(r) ≤ 22 for r ∈ {9, …, 20} and δ_(C_(29, 64))(r) ≤ 28 for r ∈ {0, …, 8}. Independent integer programming (Remark (in the paper)) indicates that all 21 upper bounds are exact (δ ∈ {20, 21, 22, 28}); producing a portable, verifier-replayable optimality certificate (e.g., branch-and-bound tree or dual weights) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_row-deletion-fragility-column-deletion-recovery.pdf |  | `24fcc2901faa6f00fc3c2a49c55eedc81e21c979bfed32533fb7e7adc9e70550` | [Zenodo](https://zenodo.org/records/25827489/files/Jung_2026_row-deletion-fragility-column-deletion-recovery.pdf?download=1) |
| row-deletion-fragility-column-deletion-recovery-reproduction-1.0.4.zip |  | `4b95152e817ce812e52f4968470a0521fd7f22fc0c8857a807fbb1873ff33d66` | [Zenodo](https://zenodo.org/records/25827489/files/row-deletion-fragility-column-deletion-recovery-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ROUX_ROW_DELETION_PASS checks=94 fails=0 ast_zero=(0, 0, 0, 0, 0, 0, 0)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25827489](https://doi.org/10.5281/zenodo.25827489) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25656499](https://doi.org/10.5281/zenodo.25656499) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617876](https://doi.org/10.5281/zenodo.25617876) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548813](https://doi.org/10.5281/zenodo.25548813) |

## Cite

```bibtex
@misc{jung25313491,
  author = {Jung, Henry Chan},
  title = {Row-Deletion Fragility and Column-Deletion Recovery in Roux Binary Covering Arrays of Strength Three},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827489}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
