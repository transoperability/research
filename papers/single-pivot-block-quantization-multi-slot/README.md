# Single-Pivot Block Quantization and Multi-Slot Attainment in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25513404](https://doi.org/10.5281/zenodo.25513404) · [All versions: 10.5281/zenodo.25406913](https://doi.org/10.5281/zenodo.25406913) · [Zenodo record](https://zenodo.org/records/25513404)

**Keywords:** laminar hierarchy, jump-peel, multi-slot multiplicities, block quantization, single-pivot, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under strict integer convexity (q_(p) > 0), each site carries at most one tie slot at the common water level λ_(r), and Corollary 1 of proved that the deepest skipped level j = k − 1 always attains the fiber-tight outer spill c_(min)^(ℱ(k))(k − 1) on every nonempty reachable fiber ℱ_(r)(k) of any laminar depth L ≥ 3. Here we resolve Open Question 1 of by relaxing strict convexity to allow multi-slot site multiplicities c_(p) ≥ 1 (e.g., piecewise-linear or linear sites with q_(p) = 0). Because a pre-peel site permutation σ ∈ S_(|S_(r)|) exhausts sites sequentially, it creates a single-pivot block constraint: every site before the unique pivot site p^(*) contributes all c_(p) slots, p^(*) contributes a partial block 1 ≤ r^(*) ≤ c_(p^(*)), and all later sites contribute zero. We prove three exact results: (i) Theorem 1, a minimal L = 3 counterexample showing that ’s unconditional attainment at j = k − 1 fails under multi-slot multiplicities (gap(1) = 1 > 0 on multislot_l3_c2); (ii) Theorem 2, an exact necessary-and-sufficient single-pivot subset-sum characterization of all realizable ring tie-hit tuples (d_(r), …, d_(L)); and (iii) Corollary 1, the Uniform-c Block Quantization Law: whenever all sites share multiplicity c ≥ 2 and c ∣ m_(r), no partial block can occur, so a_(k − 1)^(*, ℱ(k)) = c⌊a_(k − 1)^(max, ℱ(k))/c⌋ and gap(k − 1) = a_(k − 1)^(max, ℱ(k)) mod c. Pure-integer dual-mode verification across 10 curated uniform and mixed instances (L ∈ {3, 4, 5}, 231 box-tuple checks) confirms exact agreement with zero mismatches.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_single-pivot-block-quantization-multi-slot.pdf](Jung_2026_single-pivot-block-quantization-multi-slot.pdf) | 138,394 | `1075ee2e9a510558c9aa2dde1759f03e8ed68eb108bc7b00c1d2c21f34e0574b` | [Zenodo](https://zenodo.org/records/25513404/files/Jung_2026_single-pivot-block-quantization-multi-slot.pdf?download=1) |
| single-pivot-block-quantization-multi-slot-reproduction-1.0.1.zip | 144,547 | `832058fbe3f903d8eb37ff6b72be14b085db400648fc9063d69861240b5b04fa` | [Zenodo](https://zenodo.org/records/25513404/files/single-pivot-block-quantization-multi-slot-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq27.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 TOTAL_REAL_D=78 TOTAL_FIB_D=20 THM2_CHECKS=231 THM2_MATCH=231 COR1_CHECKED=6 COR1_GAPS=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25513404](https://doi.org/10.5281/zenodo.25513404) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406914](https://doi.org/10.5281/zenodo.25406914) |

## Cite

```bibtex
@misc{jung25406913,
  author = {Jung, Henry Chan},
  title = {Single-Pivot Block Quantization and Multi-Slot Attainment in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25513404}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
