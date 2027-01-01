# Backlog Lower Bounds for Greedy Bamboo Garden Trimming

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.2.1 · 2026-12-27 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25675697](https://doi.org/10.5281/zenodo.25675697) · [All versions: 10.5281/zenodo.25622564](https://doi.org/10.5281/zenodo.25622564) · [Zenodo record](https://zenodo.org/records/25675697)

**Keywords:** bamboo garden trimming, greedy algorithm, online scheduling, backlog lower bound, cut-word linear program, formal verification, Lean 4, pinwheel scheduling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Jasińska and Kuszmaul (arXiv:2612.39661v1; earlier appearing in Jasińska, Kuszmaul, and Lee, arXiv:2602.18610v1) disproved the conjecture that the greedy (Reduce-Max) algorithm achieves worst-case backlog 2 for the discrete Bamboo Garden Trimming problem, constructing an n = 2702 counterexample with backlog 2.076. Earlier versions of this work (Versions 1.0.0–1.1.1) established n ≤ 3 optimality in Lean 4 (4 ≤ n^(*) ≤ 10), an n = 10 counterexample (S = 6331, ratio 12,800/6331 ≈ 2.02180), an n = 23 witness above 2.076 (3940/1893 ≈ 2.08135), and an n = 5903 staircase lower bound of 67,437/30,931 ≈ 2.18024. Version 1.2.0 adds a polyhedral cut-word analysis for the n = 10 staircase together with sharper small-sum and n ≥ 11 witnesses, divergence diagnostics, and bounded pool searches. Over the polyhedral cone of rate vectors sharing the 97-step cut word w^(*) of the published n = 10 witness, an exact rational linear program with nine printed nonnegative dual multipliers proves that the supremum peak ratio for this cut word is 5580/2747 ≈ 2.031306 (attained with essential ties at [1395,465,372,335, 30⁶], S = 2747, and approached arbitrarily closely by tie-free vectors; this is not a bound over all n = 10 vectors). For the same cut word w^(*), the least tie-free integer sum is S = 272, attained uniquely by [137, 46, 37, 34, 3⁶] (exact backlog 548/272 = 137/68 ≈ 2.01471, period-140 cycle below 2S), while [1757,586,469,425, 38⁶] (S = 3465) reaches exact tie-free backlog 7028/3465 = 1004/495 ≈ 2.02828. Padding the S = 272 witness yields tie-free counterexamples for every n > 10 (including n = 11, S = 273), complemented by a five-fast-bamboo n = 11 witness (S = 1968, peak 3948), exact divergence analyses for 12 → 11 compression (t = 37) and 10 → 9 slow-bamboo removal (t = 92, with post-peak essential ties at t = 140,214), and bounded pool searches (83.76M runs for n = 10, S ≤ 272 with 250 runs stopped at 2,000,000 steps; 20.75M runs for n = 9, S ≤ 200 and S = 202, zero above 2).

Open question. Open: (1) Does any n ∈ {4, …, 9} instance exceed backlog 2? (2) Does any single instance exceed backlog 2 infinitely often [cited in the paper]? Every instance in Table (in the paper) with verified cycle closure exceeds 2 only transiently before settling into a cycle below 2. (3) What is the true worst-case backlog in [2.18024, 4], and can multi-tier slow pools surpass the single-pool continuum heuristic 1/(1 − Ω) ≈ 2.3102? Start here: To reproduce or extend the n = 9 bounded pool search immediately inside the checks/ directory, run: cc -std=c99 -O3 -o search_pool search_pool.c &&./search_pool 4 5 202 202 (completes 513,638 runs in seconds, reporting above2=0, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_greedy-bamboo-trimming-bounds.pdf |  | `f727cf2265a4cc5fa151e2270ade2e10f348d1394ed24dc1d890bed6dc9f1134` | [Zenodo](https://zenodo.org/records/25675697/files/Jung_2026_greedy-bamboo-trimming-bounds.pdf?download=1) |
| greedy-bamboo-trimming-bounds-reproduction-1.2.1.zip |  | `b8b0b5f17f202e88175262eea4591de27a030060faba16dca87473df884c355a` | [Zenodo](https://zenodo.org/records/25675697/files/greedy-bamboo-trimming-bounds-reproduction-1.2.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`BambooGreedySlingshot.lean`, `CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_staircase_independent.py`, `cycle_attack.c`, `main.tex`, `raw`, `small_n_exhaustive.c`, `verify_bamboo_staircase.c` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BambooGreedySlingshot.lean`: `'BambooGreedySlingshot.T14_k6_witness_arith' does not depend on any axioms`
- `search_pool.c` (-O0, -O3): `largest ratio 280/141 at [70 24 21 14 + 6x2]`
- `cycle_attack.c`: `compiled, no output`
- `small_n_exhaustive.c`: `compiled, no output`
- `BambooSmallWitnesses.lean`: `'BambooSmallWitnesses.thm13_compression_ratios' does not depend on any axioms`
- `verify_bamboo_small.c` (-O0, -O3): `SUMMARY passed=6/6 FNV1A_64=1c1db63204fe2d2a`
- `verify_bamboo_staircase.c` (-O0, -O3): `FNV1A_64=af03b225995653ce`
- `check_staircase_independent.py` (-ISB, -ISBO): `CHECKS 25 PASSED 25 FAILED 0`
- `check_cut_word_lp.py` (-ISB, -ISBO): `FAILURES 0`
- `check_small_sum_same_word.py` (-ISB, -ISBO): `PASS 272 is the least tie-free sum for this cut word, attained once`
- `check_witnesses.py` (-ISB, -ISBO): `FAILURES 0`
- `verify_bamboo_small.py` (-ISB, -ISBO): `SUMMARY passed=6/6 FNV1A_64=1c1db63204fe2d2a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.2.1 | 2026-12-27 | [10.5281/zenodo.25675697](https://doi.org/10.5281/zenodo.25675697) |
| 1.2.0 | 2026-12-27 | [10.5281/zenodo.25669444](https://doi.org/10.5281/zenodo.25669444) |
| 1.1.1 | 2026-12-26 | [10.5281/zenodo.25650808](https://doi.org/10.5281/zenodo.25650808) |
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25628755](https://doi.org/10.5281/zenodo.25628755) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622565](https://doi.org/10.5281/zenodo.25622565) |

## Cite

```bibtex
@misc{jung25622564,
  author = {Jung, Henry Chan},
  title = {Backlog Lower Bounds for Greedy Bamboo Garden Trimming},
  year = {2026},
  version = {1.2.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25675697}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
