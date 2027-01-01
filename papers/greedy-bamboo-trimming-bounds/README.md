# Greedy Bamboo Garden Trimming: Stronger Lower Bounds, a 23-Bamboo Witness Above 2.076, and Formal n ≤ 3 Optimality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.1 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25650808](https://doi.org/10.5281/zenodo.25650808) · [All versions: 10.5281/zenodo.25622564](https://doi.org/10.5281/zenodo.25622564) · [Zenodo record](https://zenodo.org/records/25650808)

**Keywords:** bamboo garden trimming, greedy algorithm, online scheduling, backlog lower bound, formal verification, Lean 4, pinwheel scheduling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Jasińska and Kuszmaul (arXiv:2612.39661v1; earlier appearing in Jasińska, Kuszmaul, and Lee, arXiv:2602.18610v1) disproved the conjecture that the greedy (Reduce-Max) algorithm achieves worst-case backlog 2 for the discrete Bamboo Garden Trimming problem, constructing an n = 2702 counterexample with backlog 2.076 (and noting in Section 2.1 that their counterexamples use 1200–3000 bamboos). This revision strengthens our Version 1.0.0 bounds, formalizes n ≤ 3 optimality in Lean 4, and corrects one literature sentence and one proof step of Version 1.0.0. In Proposition, an explicit n = 5903 staircase instance (k6) with zero distinct-rate ties up to peak reaches backlog 67,437/30,931 ≈ 2.18024 at step t = 40,583 and settles into a cycle below 2 under both tie-breaking rules, certifying its exact infinite-horizon backlog (improving on Version 1.0.0’s 8,284,995/3,818,921 ≈ 2.16946 and Jasińska–Kuszmaul’s 2.076); a companion n = 2729 instance (k5) attains 306,625/141,252 ≈ 2.17077. In Proposition, a 23-bamboo instance (inst23, S = 5679) reaches exact backlog 11,820/5679 = 3940/1893 ≈ 2.08135 > 2.076 at t = 196 (the smallest such instance we found in a search on 2026-12-25 covering arXiv, GitHub issue records, and citing work; Version 1.0.0’s smallest was n = 1538), an n = 18 instance (inst18) reaches 5420/2655 = 1084/531 ≈ 2.04143, and Version 1.0.0’s n = 10 and n = 7454 instances are certified by cycle closure to have exact backlogs 12,800/6331 ≈ 2.02180 and 8,284,995/3,818,921 ≈ 2.16946. In Proposition, we give a complete Lean 4 proof that Greedy never exceeds backlog 2 for n ≤ 3 under any tie-breaking rule, confining the minimum counterexample size to 4 ≤ n^(*) ≤ 10. The k5 and k6 instances are verified by exact integer simulation only; inst18, inst23, and n ≤ 3 optimality are additionally checked in Lean 4. Two unrefereed online reports dated 2026-12-24 are cited and exceeded. Whether any single instance exceeds 2 infinitely often remains open.

Open question. Infinitely-often question (from [cited in the paper]): Does there exist a single BGT instance on which Greedy exceeds backlog 2 infinitely often? Every instance in Table (in the paper) with verified cycle closure exceeds 2 only transiently before settling into a cycle below 2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_greedy-bamboo-trimming-bounds.pdf](Jung_2026_greedy-bamboo-trimming-bounds.pdf) | 198,809 | `182f939e6bc3de75cd1a18fb8d23f27eec3d9f6cfd7c7025ba0c51b936572c60` | [Zenodo](https://zenodo.org/records/25650808/files/Jung_2026_greedy-bamboo-trimming-bounds.pdf?download=1) |
| greedy-bamboo-trimming-bounds-reproduction-1.1.1.zip | 278,027 | `16514ec5f07d4242b7a0874c90e562462babba7081084f5903f4cea9f5aff55c` | [Zenodo](https://zenodo.org/records/25650808/files/greedy-bamboo-trimming-bounds-reproduction-1.1.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`BambooGreedySlingshot.lean`, `CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_staircase_independent.py`, `cycle_attack.c`, `main.tex`, `raw`, `small_n_exhaustive.c`, `verify_bamboo_staircase.c` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BambooGreedySlingshot.lean`: `'BambooGreedySlingshot.T14_k6_witness_arith' does not depend on any axioms`
- `cycle_attack.c`: `compiled, no output`
- `small_n_exhaustive.c`: `compiled, no output`
- `verify_bamboo_staircase.c` (-O0, -O3): `FNV1A_64=af03b225995653ce`
- `check_staircase_independent.py` (-ISB, -ISBO): `CHECKS 25 PASSED 25 FAILED 0`
- `verify_bamboo_staircase.py` (-ISB, -ISBO): `FNV1A_64=af03b225995653ce`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.1 | 2026-12-26 | [10.5281/zenodo.25650808](https://doi.org/10.5281/zenodo.25650808) |
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25628755](https://doi.org/10.5281/zenodo.25628755) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622565](https://doi.org/10.5281/zenodo.25622565) |

## Cite

```bibtex
@misc{jung25622564,
  author = {Jung, Henry Chan},
  title = {Greedy Bamboo Garden Trimming: Stronger Lower Bounds, a 23-Bamboo Witness Above 2.076, and Formal n ≤ 3 Optimality},
  year = {2026},
  version = {1.1.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650808}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
