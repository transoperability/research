# Non-Minimality of the Random-Order Permanent Row Factor along One Support-3 Ray

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25684901](https://doi.org/10.5281/zenodo.25684901) · [All versions: 10.5281/zenodo.25670536](https://doi.org/10.5281/zenodo.25670536) · [Zenodo record](https://zenodo.org/records/25684901)

**Keywords:** matrix permanent, random-order entropy, row factor, Farkas induction, nonnegative matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. The Nguyen (arXiv:2612.40351v1, Open Problem 5, p. 19) asked whether the random-order permanent row factor ℛ is pointwise minimal among all symmetric, zero-invariant functions 𝒩 on nonnegative vectors satisfying per A ≤ _i=1^n N(a_i) in every dimension. We answer this question in the negative along a single non-uniform support-3 ray: at a_0 = (1, (1)/(20), (1)/(20)), an explicit globally valid row factor 𝒩^(*) achieves N^*(a_0) = (1003121)/(1000000) = 1.003121 < 1.0031432… = R(a_0),while falling back to the row sum ∥x∥₁ outside the positive ray ℝ_(> 0)a₀. Combined with the 3 × 3 circulantI_3 + {1}{20}(J_3 - I_3), the infimum of all valid row factors at a₀ lies in [1.0025766, 1.003121]. Scope and Verification. This construction proves non-minimality only on the ray ℝ_(> 0)a₀ and does not dominate ℛ globally. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic) confirms all 51 column-expansion steps (19 + 14 + 18), the rigorous logarithmic separation (3log ℛ(a₀) − 3log c ≥ 6.64 × 10⁻⁵), per B ≤ Φ(B) on all 113,299 matrices of class ℬ_(m) (m ≤ 4), and per B ≤ c⁵ on all 278,256 size-5 full-row matrices. A limited arXiv search found no follow-up.

Open question. Does there exist a valid symmetric, zero-invariant row factor 𝒩 satisfying 𝒩(x) ≤ ℛ(x) for every nonnegative vector x simultaneously, with strict inequality 𝒩(a) < ℛ(a) at some point off the ray ℝ_(> 0)a₀?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| row-factor-nonminimality-support3-ray-reproduction-1.0.2.zip |  | `5efec77e59ada6fed2c874d69a10f6c230cafa3362c31f1990ec4e3cc910cae4` | [Zenodo](https://zenodo.org/records/25684901/files/row-factor-nonminimality-support3-ray-reproduction-1.0.2.zip?download=1) |
| Jung_2026_row-factor-nonminimality-support3-ray.pdf |  | `1db6d58d0109803ab2137a501611df9b1caf860f6f63673e57397a7459f7aad0` | [Zenodo](https://zenodo.org/records/25684901/files/Jung_2026_row-factor-nonminimality-support3-ray.pdf?download=1) |

## Machine check before release

- `PermanentRowFactorNonminimality.lean`: `'PermanentRowFactorNonminimality.T11_odd_dim_C3_exact_rational' does not depend on any axioms`
- `verify_nguyen_2612_40351_c99.c` (-O0, -O3): `FNV1A_64=97f89fad0cf2c53b`
- `check_row_factor_independent.py` (-ISB, -ISBO): `SUMMARY failures=0`
- `verify_nguyen_2612_40351.py` (-ISB, -ISBO): `FNV1A_64=97f89fad0cf2c53b`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25684901](https://doi.org/10.5281/zenodo.25684901) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25677142](https://doi.org/10.5281/zenodo.25677142) |
| 1.0.0 | 2026-12-27 | [10.5281/zenodo.25670537](https://doi.org/10.5281/zenodo.25670537) |

## Cite

```bibtex
@misc{jung25670536,
  author = {Jung, Henry Chan},
  title = {Non-Minimality of the Random-Order Permanent Row Factor along One Support-3 Ray},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25684901}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
