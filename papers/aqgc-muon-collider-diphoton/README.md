# Exact Partial-Wave Unitarity, Vertex Degeneracy, Positivity-Wedge Endpoints, and Interference Brackets for Diphoton-Plus-Missing-Energy aQGCs at Muon Colliders

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25616583](https://doi.org/10.5281/zenodo.25616583) · [All versions: 10.5281/zenodo.25616582](https://doi.org/10.5281/zenodo.25616582) · [Zenodo record](https://zenodo.org/records/25616583)

**Keywords:** anomalous quartic gauge couplings, muon collider, partial-wave unitarity, positivity bounds, vector boson scattering, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Guo, Wang, and Yang (arXiv:2612.26827v1, December 2026) analyzed thirteen dimension-8 anomalous quartic gauge coupling (aQGC) operators in μ⁺μ⁻ → νν̄γγ at high-energy muon colliders, deriving partial-wave unitarity bounds, a forward-positivity wedge on (C_(M₁), C_(M₇)), and cut-versus-BDT sensitivity gains. This note provides an exact rational reproduction of their unitarity and sensitivity inputs together with four algebraic extensions—it does not resolve their closing remark on adding a second collider channel to lift the C_(M₁) − C_(M₇)/2 degeneracy. First, exact polynomial Wigner-d_(λλ^(′))^(J) integration of their Table 2 high-energy amplitudes recovers all thirteen single-operator prefactors in Eqs. (2.5)–(2.6), exhibits the single-channel J = 0 linear forms 12α₂ + 3α₃ (+ + ++) and 12α₂ + 3α₃ + 4α₄ (+ + −−) together with the J = 0-blind point (−1, 4, 0) and single-channel α₄ squared ratio |T²(+ − +−)/T⁰(+ + −−)|² = 9/50, and gives the exact singular values of an explicit 2 × 3 parity-eigenstate inelastic J = 0 matrix (yielding 12α₂ + 3α₃ + 2α₄, ratio 9/25, and single-operator squared-norm tightening factors 4, 2, 1). Second, the 13-to-5 WWγγ vertex map has exact rank 5 and nullity 8 (five mixed-M and three transverse-T kernel directions): at process level the mixed-M ratios (M₀: M₂: M₄ and M₁: M₃: M₅: M₇) track Table 8’s 10 TeV endpoints within 0.48% at the table-inferred s_(W)² = 0.2337, whereas the transverse-T vertex degeneracy is lifted by triboson diagrams (Table 11 gives T₁/T₆ = 1.79 rather than c_(W)²/s_(W)² ≈ 3.28). Third, intersecting the Eq. (5.3) positivity wedge with C_(M₁) − C_(M₇)/2 = c on C_(M₃) = 0 yields the exact closed segment C_(M₁) ∈ [c/2, 2c] ([4.8925, 19.57] TeV⁻⁴ at c = 9.785 TeV⁻⁴, matching p. 24). Fourth, under equal quadratic-count coefficients (a, b) across two selections, positive interference enforces 1-√(D_2/D_1) < R_2^+ < 1-D_2/D_1; for T₁ at 10 TeV, Table 9’s 53.2% and 64.3% shares imply slightly distinct (a, b) across cuts and BDT (a ≈ 27.85 vs. 26.71, b ≈ 23.11 vs. 23.73), while the observed gain R₂⁺ = 41.05% lies strictly inside the idealized bracket (31.60%, 53.22%) and R₂ = 27.47% falls below it. All claims are checked by float-free Python and ISO C99 exact-rational scripts and accompanied by a Lean 4 formalization.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| aqgc-muon-collider-diphoton-reproduction-1.0.0.zip | 243,944 | `464add848d0db2b1a8badf205ddfbe6fb35258d3449828e171bea5e3f1cb9d92` | [Zenodo](https://zenodo.org/records/25616583/files/aqgc-muon-collider-diphoton-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_aqgc-muon-collider-diphoton.pdf](Jung_2026_aqgc-muon-collider-diphoton.pdf) | 171,435 | `515edfa0347e3ed427354c0d03e1dc0760cf741044522ec4b7ad67d36b209cd1` | [Zenodo](https://zenodo.org/records/25616583/files/Jung_2026_aqgc-muon-collider-diphoton.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AqgcMuonCollider.lean`: `'AqgcMuonCollider.thm4b_10tev_t1_bracket_and_negative_control' does not depend on any axioms`
- `verify_aqgc_muon_c.c` (-O0, -O3): `SUMMARY | PASSED=5 | FAILED=0`
- `check_independent_aqgc_muon.py` (-ISB, -ISBO): `RESULT 6/6 PASS`
- `verify_aqgc_muon_collider_a.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 7f8490115b2e467458dbc70b375a488f51fc319ab9e23cac91359a740d20a2ff`
- `verify_aqgc_muon_collider_b.py` (-ISB, -ISBO): `VERDICT: ALL_PASS (16/16, AST_HITS=0, CERTIFIED)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616583](https://doi.org/10.5281/zenodo.25616583) |

## Cite

```bibtex
@misc{jung25616582,
  author = {Jung, Henry Chan},
  title = {Exact Partial-Wave Unitarity, Vertex Degeneracy, Positivity-Wedge Endpoints, and Interference Brackets for Diphoton-Plus-Missing-Energy aQGCs at Muon Colliders},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616583}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
