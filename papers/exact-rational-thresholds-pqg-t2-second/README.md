# Exact Rational Thresholds for PQG + T2 Second-Order Perturbation Exactness on Hastings's Excitation Set

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25340839](https://doi.org/10.5281/zenodo.25340839) · [All versions: 10.5281/zenodo.25340838](https://doi.org/10.5281/zenodo.25340838) · [Zenodo record](https://zenodo.org/records/25340839)

**Keywords:** variational 2-RDM, N-representability, T2 condition, Møller-Plesset perturbation theory, exact rational certification, semidefinite programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine exact rational breakdown thresholds for second-order Møller–Plesset (MP2) exactness of the variational two-electron reduced density matrix (v2RDM) relaxation under the positivity conditions PQG + T₂ (without linear T₂^(′) operators) on M. B. Hastings’s 8-spin-orbital shared-orbital excitation set, addressing Open Problem 1 (§8) and Supplement Table SII of M. Nakata (arXiv:2612.00908v1, 2026). Exploiting the exact U(1)⁶ ⋊ ℤ₂³ symmetry of the 70-determinant system reduces all 246 conserved-charge blocks of D₁, Q₁, P, Q, G, and T₂ to 9 independent second-order tangent coordinates. At the uncoupled-orbital parameter e₄ = 1, a five-term rank-1 dual certificate from G and T₂ together with an explicit rational primal extremizer proves e_(0, crit)(e₄ = 1) = 243/19 ≈ 12.78947, replacing the numerical bracket (12, 15) reported in Table SII; constructive finite-λ feasible density curves strictly beat the MP2 energy already at e₀ = 64/5 = 12.80 (energy gap −11/11875) and e₀ = 13 (gap −4/247). Across the uncoupled-orbital parameter e₄, we further determine the exact decoupling boundary e₄^(*) = 29/25 = 1.16, above which (and in the 7-mode model omitting orbital 4) the exact threshold stabilizes at e_(0, crit)^((7-mode)) = 13. For comparison, the PQG-only relaxation loses MP2 exactness at e_(0, crit)^(PQG) = min (e₄, 1). All rational identities are accompanied by pure standard-library Python verifiers using exact Fraction arithmetic, negative controls, an integer ISO C99 checker, and formal proof scripts. Physical appropriateness of the 8-mode shared-orbital assumption, molecular Hamiltonian realizability, and novelty beyond the checked literature remain explicitly open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-rational-thresholds-pqg-t2-second-reproduction-1.0.0.zip | 123,782 | `5fe9a9255123b7508404bf4826343999091a67ff4bf443c412a0c9b5542ea6c4` | [Zenodo](https://zenodo.org/records/25340839/files/exact-rational-thresholds-pqg-t2-second-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-rational-thresholds-pqg-t2-second.pdf](Jung_2026_exact-rational-thresholds-pqg-t2-second.pdf) | 90,963 | `ed2b210bb78631fd9d56f65e277f6ed84717bf6ec8355c491577fdeae698b8ee` | [Zenodo](https://zenodo.org/records/25340839/files/Jung_2026_exact-rational-thresholds-pqg-t2-second.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `NakataT2Threshold.lean`: `'NakataT2Threshold.pqg_pauli_identity_le_1' depends on axioms: [propext, Quot.sound]`
- `NakataT2ThresholdE4Star2925.lean`: `'NakataT2E4Star.witness_e4_1159_1000_breaks_13' does not depend on any axioms`
- `verify_nakata_t2_threshold.c` (-O0, -O3): `C_VERIFY_STATUS=PASS checks=948 fails=0 crit_e4_1=243/19 crit_7mode=13 gap_e0_13=-4/247`
- `verify_nakata_e4star_2925_5zero.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS pos=667_667 neg=3_3 checks=670_670`
- `verify_nakata_t2_threshold.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS pos=1014_1014 neg=3_3 checks=1017_1017`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25340839](https://doi.org/10.5281/zenodo.25340839) |

## Cite

```bibtex
@misc{jung25340838,
  author = {Jung, Henry Chan},
  title = {Exact Rational Thresholds for PQG + T2 Second-Order Perturbation Exactness on Hastings's Excitation Set},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25340839}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
