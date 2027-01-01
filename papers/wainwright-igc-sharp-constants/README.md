# Exact Constants, Parity Sharpness, and Reference-Scaling Analysis for Interaction Growth Complexity in Product-Reference Discrete Diffusion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25665030](https://doi.org/10.5281/zenodo.25665030) · [All versions: 10.5281/zenodo.25589130](https://doi.org/10.5281/zenodo.25589130) · [Zenodo record](https://zenodo.org/records/25665030)

**Keywords:** discrete diffusion, interaction growth complexity, total correlation, dual total correlation, information geometry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the information-geometric theory of product-reference discrete diffusion developed by Wainwright (arXiv:2608.28949v1, dated September 1, 2026), Corollary 2 (eq. (24), p. 17) bounds the aggregate interaction growth complexity by G(0, 1) ≤ 2min {TC(Z), DTC(Z)} under the product-reference diffusion model. Keeping the same assumptions as Corollary 2, we track the exact boundary values of the ratio function R(x) from Section 5.1.4 (pp. 25–26) to obtain G(0,1) ≤ min(Z), (9)/(8)DTC(Z). The constant 1 on TC(Z) follows directly in one line from the Section 5.1.4 endpoint bound E (t/s)³ ≥ E, where E = s²(1 − t²)/(t²(1 − s²)), whereas the constant 9/8 on DTC(Z) comes from tracking R(0): the lower-half-plane weight W_(DTC)(s) = 2/((2 − s)(1 + s)) attains its unique minimum 8/9 at s = 1/2 (η = −ln 3). We prove that sup G(0, 1)/TC(Z) = 1 using d-bit parity codes, and record numerical evidence (not a proof) that G(0, 1)/DTC(Z) approaches 1 along repetition codes. For bivariate laws under marginal-matched references, we establish the exact identity G(0,1) = (1)/(2)(I(Z_1;Z_2) - _0^1 F(u) du), where F(u) = D_(KL)(uP + (1 − u)P₁ ⊗ P₂ ∥ P₁ ⊗ P₂). Finally, for the two forbidden-pair ensembles in Section 3.2.3 (p. 14, Figs. 4–5), we present formal leading-order asymptotics and compare the asymmetric mixed reference ν^(*) = (δ₀, Ber(1/2)) against uniform, absorbing, and marginal-matched references: ν^(*) strictly beats the uniform reference on both ensembles and strictly beats absorbing and marginal-matched references on Ensemble B, while on Ensemble A it ties the absorbing reference at leading order ((1)/(2) d) and exceeds it by an O(1) constant (≈ 0.68). Wainwright does not state the factor 2 as an open problem or ask for the sharp constant; this note documents the exact constant tracking and reference-scaling calculations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| wainwright-igc-sharp-constants-reproduction-1.0.3.zip |  | `b6860629a455942ee1cfe7d86d5a2f40e3ba7dcc2887b4170bddaf15006d703b` | [Zenodo](https://zenodo.org/records/25665030/files/wainwright-igc-sharp-constants-reproduction-1.0.3.zip?download=1) |
| Jung_2026_wainwright-igc-sharp-constants.pdf |  | `b48aadfd564f3ced1c7f34a125b0e2990c7d53eb04909918fdb453de5df1a866` | [Zenodo](https://zenodo.org/records/25665030/files/Jung_2026_wainwright-igc-sharp-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `wainwright_2608_28949_igc_sharp_constants.lean`: `'Wainwright2608.thm16_asymmetric_simultaneous_dominance' does not depend on any axioms`
- `verify_wainwright_2608_28949.c` (-O0, -O3): `FNV1A_64=1ded5fe6c0b2c836`
- `check_independent_wainwright_igc.py` (-ISB, -ISBO): `INDEPENDENT_CHECK: PASSED=31 FAILED=0 TOTAL=31 MUTATION=0`
- `verify_wainwright_2608_28949.py` (-ISB, -ISBO): `FNV1A_64=1ded5fe6c0b2c836`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25665030](https://doi.org/10.5281/zenodo.25665030) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25649937](https://doi.org/10.5281/zenodo.25649937) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25589899](https://doi.org/10.5281/zenodo.25589899) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25589131](https://doi.org/10.5281/zenodo.25589131) |

## Cite

```bibtex
@misc{jung25589130,
  author = {Jung, Henry Chan},
  title = {Exact Constants, Parity Sharpness, and Reference-Scaling Analysis for Interaction Growth Complexity in Product-Reference Discrete Diffusion},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25665030}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
