# The 3/2-Barrier Dichotomy and Four Exact Ratios for Chore Picking Sequences

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25837440](https://doi.org/10.5281/zenodo.25837440) · [All versions: 10.5281/zenodo.25818265](https://doi.org/10.5281/zenodo.25818265) · [Zenodo record](https://zenodo.org/records/25837440)

**Keywords:** chore division, maximin share, picking sequences, ordinal fair division, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\\

## Abstract

Building directly on the exact algorithm, n ≤ 10 table, and two-sided pick-count/rank-list framework of Lin, Sun, and Wu (Optimal Picking Sequences for Chores, arXiv:2612.41215v1, 2026), we extend the analysis of optimal ordinal maximin-share (MMS) chore picking ratios α_(n) across the 3/2 barrier for all n ≥ 2. First, we prove a complete dichotomy holding over all deterministic ordinal picking sequences: α_(n) < 3/2 if and only if n ∈ {2, 3, 4, 5, 6, 7, 8, 10}, and α_(n) ≥ 3/2 if and only if n = 9 or n ≥ 11. Thus n = 10 (α₁₀ = 407/273, established by Lin, Sun, and Wu) is the unique largest agent count strictly below 3/2. The infinite tail n ≥ 17 follows from exact closed-form harmonic step identities whose sum crosses 1 between S(16) = 1,442,101/1,441,440 > 1 and S(17) = 24,450,197/24,504,480 < 1, while the finite bridge n ∈ {11, …, 16} is closed by an explicitly defined exact rational pick-count propagation derived from Appendix A.1 of arXiv:2612.41215v1 (with a full branch-by-branch correspondence table to the accompanying verifier). Second, using a canonical three-regime rank-list family whose feasibility against every normalized cost vector is proved by exact nonnegative polynomial factorizations, we construct minimal periodic 3/2-MMS picking sequences within that family certifying four new exact optimal ratios beyond n = 10: α₁₁ = α₁₂ = α₁₃ = α₁₅ = 3/2 with block lengths q = 112,144,243,420 (and independently re-confirm α₉ = 3/2 at q = 49). Third, we isolate the canonical bottlenecks at n = 14 (only k = 37) and n = 16 (eight deficit ranks, first at k = 42); whether α₁₄ or α₁₆ equals 3/2 or strictly exceeds 3/2 remains open.

Open question. (1) Does α₁₄ = 3/2 or α₁₄ > 3/2 (and likewise α₁₆)? (2) What is the smallest n^(*) with α_(n^(*)) > 3/2 strictly? (Closing the continuity/attainment argument showing α_(n) > 3/2 for all n ≥ 17 would restrict n^(*) to {14, 16, 17}.) (3) Continuing Lin, Sun, and Wu (arXiv:2612.41215v1), how does the deficit-rank pattern of the canonical family evolve for n > 16? Start here. Run python3 -I -B verify_lin_sun_wu_2612_41215_3half.py to reproduce all bounds, sequences, and exhaustive deficit rank lists; inspect the n = 14 list returned by canonical_lists_and_rates and perturb one non-middle agent at rank 37.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 3-2-barrier-dichotomy-four-exact-reproduction-1.0.3.zip |  | `8b160464fa408526fe123ee4bfd0f50a457b7de229c14aeaa2f928f98eab535f` | [Zenodo](https://zenodo.org/records/25837440/files/3-2-barrier-dichotomy-four-exact-reproduction-1.0.3.zip?download=1) |
| Jung_2026_3-2-barrier-dichotomy-four-exact.pdf |  | `b701617988500b34c64a65138d2901d57e27d73775da9bdf8fb2241e2761cda4` | [Zenodo](https://zenodo.org/records/25837440/files/Jung_2026_3-2-barrier-dichotomy-four-exact.pdf?download=1) |

## Machine check before release

- `LinSunWuChores3Half20261227.lean`: `'LinSunWu3Half.t16_boundary_contrast_n10' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_lin_sun_wu_2612_41215_3half.c` (-O0, -O3): `VERIFY_ALL_PASS=1`
- `verify_lin_sun_wu_2612_41215_3half.py` (-ISB, -ISBO): `VERIFY_ALL_PASS=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25837440](https://doi.org/10.5281/zenodo.25837440) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25830235](https://doi.org/10.5281/zenodo.25830235) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25820865](https://doi.org/10.5281/zenodo.25820865) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25818266](https://doi.org/10.5281/zenodo.25818266) |

## Cite

```bibtex
@misc{jung25818265,
  author = {Jung, Henry Chan},
  title = {The 3/2-Barrier Dichotomy and Four Exact Ratios for Chore Picking Sequences},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25837440}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
