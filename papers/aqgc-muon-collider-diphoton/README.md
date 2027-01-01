# Exact Partial-Wave Unitarity, Vertex Degeneracy, Positivity-Wedge Endpoints, and Interference Brackets for Diphoton-Plus-Missing-Energy aQGCs at Muon Colliders

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25668215](https://doi.org/10.5281/zenodo.25668215) · [All versions: 10.5281/zenodo.25616582](https://doi.org/10.5281/zenodo.25616582) · [Zenodo record](https://zenodo.org/records/25668215)

**Keywords:** anomalous quartic gauge couplings, muon collider, partial-wave unitarity, positivity bounds, vector boson scattering, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Guo, Wang, and Yang (arXiv:2612.26827v1, December 2026) analyzed thirteen dimension-8 anomalous quartic gauge coupling (aQGC) operators in μ⁺μ⁻ → νν̄γγ at high-energy muon colliders, deriving partial-wave unitarity bounds, a forward-positivity wedge on (C_(M₁), C_(M₇)), and cut-versus-BDT sensitivity gains. This note provides an exact rational reproduction of their unitarity and sensitivity inputs together with four algebraic extensions—it does not resolve their closing remark on adding a second collider channel to lift the C_(M₁) − C_(M₇)/2 degeneracy. First, exact polynomial Wigner-d_(λλ^(′))^(J) integration of their Table 2 high-energy amplitudes recovers all thirteen single-operator prefactors in Eqs. (5)–(6), exhibits the single-channel J = 0 linear forms 12α₂ + 3α₃ (+ + ++) and 12α₂ + 3α₃ + 4α₄ (+ + −−) together with the J = 0-blind point (−1, 4, 0) and single-channel α₄ squared ratio |T²(+ − +−)/T⁰(+ + −−)|² = 9/50, and gives the exact singular values of an explicit 2 × 3 parity-eigenstate inelastic J = 0 matrix (yielding 12α₂ + 3α₃ + 2α₄, ratio 9/25, and single-operator squared-norm tightening factors 4, 2, 1). Second, the 13-to-5 WWγγ vertex map has exact rank 5 and nullity 8 (five mixed-M and three transverse-T kernel directions): Table 8’s 10 TeV endpoints agree with the exact mixed-M vertex ratios (M₀: M₂: M₄ and M₁: M₃: M₅: M₇) within 0.48% at the Table 3-inferred s_(W)² = 0.2337, consistent with mixed-M degeneracies surviving at process level, whereas for transverse-T operators Table 11 gives T₁/T₆ = 1.79 rather than c_(W)²/s_(W)² ≈ 3.28, showing that additional topologies beyond the WWγγ vertex (such as triboson production included in the simulation) break the transverse-T degeneracy at process level. Third, intersecting the Eq. (28) positivity wedge with C_(M₁) − C_(M₇)/2 = c on the C_(M₃) = 0 slice yields the exact closed segment C_(M₁) ∈ [c/2, 2c] ([4.8925, 19.57] TeV⁻⁴ at c = 9.785 TeV⁻⁴). Fourth, under equal quadratic-count coefficients (a, b) across two selections, positive interference enforces 1-√(D_2/D_1) < R_2^+ < 1-D_2/D_1; for T₁ at 10 TeV, the 52.2% (cuts, Sec. 5.3) and 64.3% (BDT, Table 9) linear interference shares imply slightly distinct (a, b) across cuts and BDT (a ≈ 27.33 vs. 26.71, b ≈ 23.61 vs. 23.73 for C in 10⁻³ TeV⁻⁴), while the observed gain R₂⁺ = 41.05% lies strictly inside both the idealized bracket (31.60%, 53.22%) and the exact unequal-selection corollary bracket (30.82%, 53.47%) (with R₂ = 27.47% falling below both). All claims are checked by float-free Python and ISO C99 exact-rational scripts and accompanied by a Lean 4 formalization.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| aqgc-muon-collider-diphoton-reproduction-1.0.2.zip |  | `f0527fe62adae9b73b4ed80648f8cb28cc90daaa1503c92162ffc6b3925b9a63` | [Zenodo](https://zenodo.org/records/25668215/files/aqgc-muon-collider-diphoton-reproduction-1.0.2.zip?download=1) |
| Jung_2026_aqgc-muon-collider-diphoton.pdf |  | `4eba9bf1b2f05e690e854285c3df41c1fa85353876f87d74a9bb5d1df5f06f02` | [Zenodo](https://zenodo.org/records/25668215/files/Jung_2026_aqgc-muon-collider-diphoton.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AqgcMuonCollider.lean`: `'AqgcMuonCollider.thm4b_10tev_t1_bracket_and_negative_control' does not depend on any axioms`
- `verify_aqgc_muon_c.c` (-O0, -O3): `SUMMARY | PASSED=5 | FAILED=0`
- `check_independent_aqgc_muon.py` (-ISB, -ISBO): `RESULT 7/7 PASS`
- `verify_aqgc_muon_collider_a.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 57f9a9741381940e5c51081c085cdd46fbc147e78915d508d7290a212d93c45a`
- `verify_aqgc_muon_collider_b.py` (-ISB, -ISBO): `VERDICT: ALL_PASS (16/16, AST_HITS=0, CERTIFIED)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25668215](https://doi.org/10.5281/zenodo.25668215) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25653296](https://doi.org/10.5281/zenodo.25653296) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616583](https://doi.org/10.5281/zenodo.25616583) |

## Cite

```bibtex
@misc{jung25616582,
  author = {Jung, Henry Chan},
  title = {Exact Partial-Wave Unitarity, Vertex Degeneracy, Positivity-Wedge Endpoints, and Interference Brackets for Diphoton-Plus-Missing-Energy aQGCs at Muon Colliders},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668215}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
