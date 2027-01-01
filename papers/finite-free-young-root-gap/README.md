# Finite Free Young Inequalities for Root-Gap Densities: The Heat Flow in Every Degree and Arbitrary Convolution in Degree Three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25616709](https://doi.org/10.5281/zenodo.25616709) · [All versions: 10.5281/zenodo.25616708](https://doi.org/10.5281/zenodo.25616708) · [Zenodo record](https://zenodo.org/records/25616709)

**Keywords:** finite free convolution, Young inequality, weak supermajorization, root gaps, heat flow, real-rooted polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a monic real-rooted polynomial p(x) = _i=1^n (x - α_i) with simple roots α₁ < … < α_(n), Garza-Vargas, Srivastava, and Stier (arXiv:2602.15822v2, Theorem 2.14 and Proposition 7.1) showed that finite free additive convolution ⊞_(n) preserves the minimum root gap (mesh), yielding a finite analogue of Voiculescu’s free Young inequality at p = ∞, and asked in Remark 7.4 whether finite analogues exist for 1 ≤ p < ∞. Motivated by their Observation 7.3, we define the piecewise-constant root-gap density ρ_(p)(x):= ((n − 1)(α_(i + 1) − α_(i)))⁻¹ on [α_(i), α_(i + 1)), whose L^(∞) norm recovers their mesh quantity, and establish four results. We establish an exact algebraic telescoping identity () expresses weighted differences of Coulomb scores over all m-step spans s_(m)(k) = α_(k + m) − α_(k) as a sum of bulk difference-products and positive boundary terms. Along the finite free heat flow p_t = e^-(t)/(2)_x^2 p = p _n H_n^(t) (t ≥ 0), proves weak supermajorization s_(m)(p_(t))≻^(w)s_(m)(p) for every n ≥ 2 and 1 ≤ m ≤ n − 1, yielding ∥ρ_(p_(t))∥_(p) ≤ ∥ρ_(p)∥_(p) for all 1 ≤ p ≤ ∞ with an explicit decay rate, adjacent-gap entropy monotonicity, and a quantile-limit proof recovering Voiculescu’s ∥ρ_(μ ⊞ σ_(t))∥_(p) ≤ ∥ρ_(μ)∥_(p). For degree n = 3 and arbitrary real-rooted cubics p, q, proves g(p⊞₃q)≻^(w)g(p) and hence ∥ρ_(p⊞₃q)∥_(p) ≤ ∥ρ_(p)∥_(p) for all 1 ≤ p ≤ ∞. Finally, shows on p(x) = x³ − 19x + 30 that the largest root gap can strictly shrink both under the heat flow (g_1(0) = -(33)/(56)) and under cubic convolution (g₍₂₎²: 49 → 38), demonstrating that weak supermajorization—not pointwise order-statistic dominance—is the right finite invariant. Arbitrary non-Hermite convolution at n ≥ 4 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| finite-free-young-root-gap-reproduction-1.0.0.zip | 228,523 | `5351fd80aa5447c4abc927bb9e0a318c6506e116fa116092f341ff806e391e21` | [Zenodo](https://zenodo.org/records/25616709/files/finite-free-young-root-gap-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_finite-free-young-root-gap.pdf](Jung_2026_finite-free-young-root-gap.pdf) | 178,853 | `0842ea9e0873116ac7dd5c312437541484499f4b234ca400e490e184684d1a21` | [Zenodo](https://zenodo.org/records/25616709/files/Jung_2026_finite-free-young-root-gap.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `raw`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `FiniteFreeYoung.lean`: `'FiniteFreeYoung.thm4_cubic_convolution_separation_witness' does not depend on any axioms`
- `verify_finite_free_young.c` (-O0, -O3): `THM4_SEPARATION_WITNESSES: heatflow_dg1=-33/56 cubic_g2sq=38<49 l2sq=49/608 PASS`
- `verify_finite_free_young.py` (-ISB, -ISBO): `THM4B_CUBIC_SEPARATION: g2_sq=38<49 span_sq=152>64 l2_sq_ratio=49/608`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616709](https://doi.org/10.5281/zenodo.25616709) |

## Cite

```bibtex
@misc{jung25616708,
  author = {Jung, Henry Chan},
  title = {Finite Free Young Inequalities for Root-Gap Densities: The Heat Flow in Every Degree and Arbitrary Convolution in Degree Three},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616709}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
