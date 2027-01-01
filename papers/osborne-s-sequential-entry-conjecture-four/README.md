# Osborne's Sequential-Entry Conjecture for Four and Five Players Under the Uniform Distribution

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25604894](https://doi.org/10.5281/zenodo.25604894) · [All versions: 10.5281/zenodo.25551860](https://doi.org/10.5281/zenodo.25551860) · [Zenodo record](https://zenodo.org/records/25604894)

**Keywords:** Osborne-Kats conjecture, sequential electoral competition, Hotelling-Downs, subgame perfect equilibrium, Fourier-Motzkin elimination, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the sequential electoral entry game Γ(F, n) with nonatomic voter distribution F and median m, Osborne conjectured in the mid-1980s that (m, OUT, …, OUT, m) is the unique subgame perfect equilibrium (SPE) outcome. Correa and Osborne (2026) refuted the strong (uniqueness) form at n = 4 and the weak (existence) form at n = 5 using nonuniform piecewise-constant densities, while leaving open the uniform case F = U[0, 1] at n = 5 (Remark 3 of arXiv:2612.23214v1). For n = 5 under U[0, 1], the strong form—uniqueness of the outcome (1/2, OUT, OUT, OUT, 1/2)—was proved and machine-verified by AFTD (OP-3782, December 18, 2026). Here we study the uniform games Γ(U[0, 1], 4) and Γ(U[0, 1], 5) together with an n-player peripheral-exclusion lemma: (i) for every n ≥ 2, any opening entry in [0, 1/6] ∪ [5/6, 1] yields Player 1 strictly less than 1/2; (ii) (1/2, OUT, OUT, 1/2) is the unique SPE outcome of Γ(U[0, 1], 4)—already a corollary of Jung for all symmetric log-concave densities—and we give an elementary uniform re-proof building on the proof of Correa and Osborne’s Proposition 3, which shows that every SPE continuation after P₁ = m is (OUT, OUT, m); and (iii) we give an independent second proof of the strong form for Γ(U[0, 1], 5), using an explicit case analysis and parametric Fourier–Motzkin tie-pattern certificates. We explicitly separate the exact rational inequalities and tie-pattern certificates checked by our Python and ISO C99 scripts from the surrounding backward-induction reasoning proved by hand.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| osborne-s-sequential-entry-conjecture-four-reproduction-1.0.4.zip |  | `2e1b634aaaab7e192bb18c4fdb86f6aaaba24d151b035fef282784d7fe56cd1c` | [Zenodo](https://zenodo.org/records/25604894/files/osborne-s-sequential-entry-conjecture-four-reproduction-1.0.4.zip?download=1) |
| Jung_2026_osborne-s-sequential-entry-conjecture-four.pdf |  | `733dafbf890d7a34faa3ea85f5bdf9038e6745a59b9c621a5f96c7c6df94e13f` | [Zenodo](https://zenodo.org/records/25604894/files/Jung_2026_osborne-s-sequential-entry-conjecture-four.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `FivePlayerStrongUniform.lean`: `'BravoLM16StrongOK5.thm12_continuum_probe_resolution' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `UniformElectoralFourFive.lean`: `'OsborneCorreaUniformSPE.lemma_C2_b_half_c_half' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_five_player_fm.c` (-O0, -O3): `OVERALL=PASS`
- `verify_uniform_4_5.c` (-O0, -O3): `UNIFORM_CONTRAST=240,600,600,480,480`
- `verify_five_player_fm.py` (-ISB, -ISBO): `OVERALL=PASS`
- `verify_uniform_4_5.py` (-ISB, -ISBO): `UNIFORM_SLIDE_SHARES=[300, 600, 540, 480, 480]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-24 | [10.5281/zenodo.25604894](https://doi.org/10.5281/zenodo.25604894) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25561410](https://doi.org/10.5281/zenodo.25561410) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25560849](https://doi.org/10.5281/zenodo.25560849) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25551861](https://doi.org/10.5281/zenodo.25551861) |

## Cite

```bibtex
@misc{jung25551860,
  author = {Jung, Henry Chan},
  title = {Osborne's Sequential-Entry Conjecture for Four and Five Players Under the Uniform Distribution},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25604894}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
