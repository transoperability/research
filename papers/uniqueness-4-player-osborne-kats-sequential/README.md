# The Quartile–Mode Inequality and Conditional Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across Symmetric Log-Concave Voter Distributions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25783078](https://doi.org/10.5281/zenodo.25783078) · [All versions: 10.5281/zenodo.25425143](https://doi.org/10.5281/zenodo.25425143) · [Zenodo record](https://zenodo.org/records/25783078)

**Keywords:** Osborne-Kats model, sequential electoral competition, subgame perfect equilibrium, log-concave distributions, median voter, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

In the 4-player Osborne–Kats sequential electoral competition game Γ(F, 4), Correa and Osborne (2026, arXiv:2612.23214v1) proved that the median outcome (m, out, out, m) is always a subgame perfect equilibrium (SPE) outcome (Proposition 3) and refuted uniqueness via an asymmetric unimodal distribution (Proposition 4). Here we give the refined positive classification and exact boundary around that counterexample: (i) for every nonatomic interval-supported distribution F, every SPE of Γ(F, 4) has exactly two entrants (including Player 1) tying at vote share 1/2 (and, for symmetric unimodal F centered at 0, we eliminate (a, out, out, −a) and narrow the remaining delayed-timing gap with a < 0 to (a, out, −a, out) with F(a/2) > 1/3); (ii) for every symmetric unimodal distribution F around m = 0 with continuous strictly positive density on an interval support (no log-concavity assumed), no (a, −a, out, out) with F(a) > 1/4 can be an SPE; (iii) every continuous symmetric log-concave density obeys the sharp quartile–mode inequality f(m) ≤ 2f(q_(1/4)) (equality iff f is Laplace on ℝ), and for every continuous strictly positive symmetric unimodal distribution satisfying the strict condition f(u) < 2f(u + q_(3/4)) for all u ∈ (q_(1/4), 0)—in particular every continuous symmetric log-concave distribution—(m, out, out, m) is the unique SPE outcome of Γ(F, 4) (assuming the timing exclusion); and (iv) the explicit coordination punisher is sharp at ratio 2 (whereas a continuous flat-segment density at ratio 2 lets Player 4 tie Player 2 for payoff 1/2, breaking the punisher, and an exact-rational witness at ratio 5/2 breaks it outright by +1/60). Whether uniqueness itself persists above ratio 2 remains open. The algebraic steps are cross-checked in two exact pipelines with zero floating-point arithmetic: a pure-Init Lean 4 module proving 15 arithmetic lemmas (integral and positional hypotheses enter as assumptions) and a pure-fractions.Fraction Python suite performing 1,320 exact rational checks on finite grids, sample points, and exact witnesses (3/3 negative controls exiting with code 1, unknown flags exiting with code 2).

Open question. (1) Complete the delayed-timing exclusion of (a, out, b, out) with F(a/2) > 1/3 (Remark (in the paper)) for all non-uniform symmetric log-concave F. (2) Does there exist a symmetric unimodal density with ratio > 2 admitting an actual non-median SPE of Γ(F, 4), or does Player 2’s inward deviation preserve uniqueness beyond ratio 2? (3) For which n ≥ 5 does symmetric log-concavity give uniqueness for Γ(F, n)? It cannot do so for every n: Dagaev [cited in the paper] shows that uniqueness fails for … Start here. Run python3 -I -S -B verification/verify_symmetric_logconcave_osborne4_addendum.py and inspect SUITE5_FLAT_SEGMENT_AND_CASE1_CHECKS.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quartile-mode-inequality-conditional-uniqueness-4.pdf |  | `646efe82e46efa343f7f48298fb52abb760d8dfc6f50af3c6e18bc1540392026` | [Zenodo](https://zenodo.org/records/25783078/files/Jung_2026_quartile-mode-inequality-conditional-uniqueness-4.pdf?download=1) |
| quartile-mode-inequality-conditional-uniqueness-4-reproduction-1.0.4.zip |  | `44df899286fe2682d2b17c9d63771ca9665b7ee260fb45bbe23aa0ec433422af` | [Zenodo](https://zenodo.org/records/25783078/files/quartile-mode-inequality-conditional-uniqueness-4-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SymmetricLogConcaveOsborne4Addendum.lean`: `'SymmetricLogConcaveOsborne4Addendum.concrete_osborne4_benchmarks' does not depend on any axioms`
- `verify_symmetric_logconcave_osborne4_addendum.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25783078](https://doi.org/10.5281/zenodo.25783078) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25777605](https://doi.org/10.5281/zenodo.25777605) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25774385](https://doi.org/10.5281/zenodo.25774385) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489300](https://doi.org/10.5281/zenodo.25489300) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25425144](https://doi.org/10.5281/zenodo.25425144) |

## Cite

```bibtex
@misc{jung25425143,
  author = {Jung, Henry Chan},
  title = {The Quartile–Mode Inequality and Conditional Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across Symmetric Log-Concave Voter Distributions},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25783078}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
