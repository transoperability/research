# Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across All Symmetric Log-Concave Voter Distributions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25489300](https://doi.org/10.5281/zenodo.25489300) · [All versions: 10.5281/zenodo.25425143](https://doi.org/10.5281/zenodo.25425143) · [Zenodo record](https://zenodo.org/records/25489300)

**Keywords:** Osborne-Kats model, sequential electoral competition, subgame perfect equilibrium, log-concave distributions, median voter, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the 4-player Osborne–Kats sequential electoral competition game Γ(F, 4), Correa and Osborne (2026, arXiv:2612.23214v1) proved that the median outcome (m, out, out, m) is always a subgame perfect equilibrium (SPE) outcome (Proposition 3) and refuted uniqueness via an asymmetric unimodal distribution (Proposition 4). Here we prove a sharp positive counterpart identifying the exact structural barrier behind that counterexample: (i) for every nonatomic interval-supported distribution F, any non-median SPE of Γ(F, 4) must take the two-entrant timing (a, b, out, out) with F((a + b)/2) = 1/2; (ii) for every symmetric unimodal distribution F around m = 0 (without log-concavity), no (a, −a, out, out) with F(a) > 1/4 can be an SPE; (iii) every symmetric log-concave density obeys the sharp quartile–mode inequality f(m) ≤ 2f(q_(1/4)) (equality iff f is Laplace), and for every symmetric unimodal distribution satisfying f(m) ≤ 2f(q_(1/4))—hence every symmetric log-concave distribution, including Uniform, Gaussian, Laplace, Logistic, Triangular, Beta(α, α) (α ≥ 1), Semicircle, and Raised Cosine—(m, out, out, m) is the unique SPE outcome of Γ(F, 4); and (iv) an explicit exact-rational symmetric unimodal witness with f(m)/f(q_(1/4)) = 5/2 > 2 breaks the explicit coordination punisher, demonstrating sharpness of the threshold. All 15 algebraic and sign-elimination lemmas are formally verified in pure-Init Lean 4 (zero sorry, zero warnings) and cross-checked by an exact rational Python suite (1,313/1,313 checks passing, 3/3 negative controls aborting cleanly).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_uniqueness-4-player-osborne-kats-sequential.pdf](Jung_2026_uniqueness-4-player-osborne-kats-sequential.pdf) | 105,276 | `db780ae05e9f24821f518fea6cef42f616ea9444534dbc5830f88a7ae4a42d0c` | [Zenodo](https://zenodo.org/records/25489300/files/Jung_2026_uniqueness-4-player-osborne-kats-sequential.pdf?download=1) |
| uniqueness-4-player-osborne-kats-sequential-reproduction-1.0.1.zip | 126,836 | `e4a021631fbb09680b4c2e8f5cd13f6387970ef7458040b4e0193b05a0311aa9` | [Zenodo](https://zenodo.org/records/25489300/files/uniqueness-4-player-osborne-kats-sequential-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SymmetricLogConcaveOsborne4Addendum.lean`: `'SymmetricLogConcaveOsborne4Addendum.concrete_osborne4_benchmarks' does not depend on any axioms`
- `verify_symmetric_logconcave_osborne4_addendum.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489300](https://doi.org/10.5281/zenodo.25489300) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25425144](https://doi.org/10.5281/zenodo.25425144) |

## Cite

```bibtex
@misc{jung25425143,
  author = {Jung, Henry Chan},
  title = {Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across All Symmetric Log-Concave Voter Distributions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25489300}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
