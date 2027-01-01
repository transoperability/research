# Finite Free Young Inequalities for Root-Gap Densities: Heat Flow, Cubics, and All-Degree Span Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25816711](https://doi.org/10.5281/zenodo.25816711) · [All versions: 10.5281/zenodo.25616708](https://doi.org/10.5281/zenodo.25616708) · [Zenodo record](https://zenodo.org/records/25816711)

**Keywords:** finite free convolution, root-gap density, Young inequality, weak supermajorization, Hermite heat flow, real-rooted polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a monic real-rooted polynomial p(x) = _i=1^n (x - α_i) with simple roots α₁ < … < α_(n), Garza-Vargas, Srivastava, and Stier (arXiv:2602.15822v2, Theorem 2.14 and Proposition 7.1) showed that finite free additive convolution ⊞_(n) does not decrease the minimum root gap (mesh), yielding a finite analogue of the free Young inequality at p = ∞, and asked in Remark 7.4 whether finite analogues exist for 1 ≤ p < ∞. Motivated by their Observation 7.3, we define the piecewise-constant root-gap density ρ_(p)(x):= ((n − 1)(α_(i + 1) − α_(i)))⁻¹ on [α_(i), α_(i + 1)), whose L^(∞) norm recovers their mesh quantity, and establish the following results. We prove an exact algebraic telescoping identity () expressing weighted differences of Coulomb scores over all m-step spans s_(m)(k) = α_(k + m) − α_(k) as a sum of bulk difference-products and boundary terms, all nonnegative for nonnegative nonincreasing weights. Along the finite free heat flow p_t = e^-(t)/(2)_x^2 p = p _n H_n^(t) (t ≥ 0), proves weak supermajorization s_(m)(p_(t))≺^(w)s_(m)(p) for every n ≥ 2 and 1 ≤ m ≤ n − 1, yielding ∥ρ_(p_(t))∥_(p) ≤ ∥ρ_(p)∥_(p) for all 1 ≤ p ≤ ∞ with an explicit decay rate, a quantitative stability bound ∥ρ_(p_(t))∥_(p)^(−p/(p − 1))−∥ρ_(p)∥_(p)^(−p/(p − 1)) ≥ 2(n − 1)∫₀^(t)D(p_(s))⁻¹ ds ≥ 2(n − 1)t/D(p_(t)) (Corollary), adjacent-gap entropy monotonicity, and a quantile-limit proof recovering ∥ρ_(μ ⊞ σ_(t))∥_(p) ≤ ∥ρ_(μ)∥_(p). For degree n = 3 and arbitrary real-rooted cubics p, q, proves g(p⊞₃q)≺^(w)g(p) and ∥ρ_(p⊞₃q)∥_(p) ≤ ∥ρ_(p)∥_(p) for all 1 ≤ p ≤ ∞, with equality for 1 < p < ∞ if and only if q(x) = (x − c)³. shows on p(x) = x³ − 19x + 30 that the largest root gap can strictly shrink both under the heat flow (g_1(0) = -(33)/(56)) and under cubic convolution (g₍₂₎²: 49 → 38), demonstrating that weak supermajorization—not pointwise order-statistic dominance—is the right finite invariant. For arbitrary real-rooted polynomials p, q in every degree n ≥ 2, Proposition recalls the known root majorization α + β̄1 ≺ γ (Marcus; Leake–Ryder) and draws from it the full m-span sum inequality ∑_j=1^n-m s_m(p _n q)_j ≥ ∑_j=1^n-m s_m(p)_j and D(p⊞_(n)q) ≥ D(p) in every degree, with equality in majorization if and only if q has a single repeated root. Finally, Proposition gives exact rational Sturm-certified witnesses showing that c ↦ ∥ρ_(p − cp^(′))∥₂ is not monotone nonincreasing on [0, ∞): a degree-7 polynomial with ∥ρ_(p₄₅₀)∥₂ > ∥ρ_(p₃₀₀)∥₂ and a degree-4 polynomial with ∥ρ_(p₆₂₆₄)∥₂ > ∥ρ_(p₄₁₇₆)∥₂, ruling out stepwise monotonicity along single-factor deformations. Arbitrary non-Hermite convolution at n ≥ 4 for intermediate partial sums remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| finite-free-young-root-gap-reproduction-1.0.3.zip |  | `37919a6a2d25f5f32e9334fdef30fca99703ba6b7508447f443727a8d6460bfd` | [Zenodo](https://zenodo.org/records/25816711/files/finite-free-young-root-gap-reproduction-1.0.3.zip?download=1) |
| Jung_2026_finite-free-young-root-gap.pdf |  | `dc911b93c3c07b90ab4ff9176f3712a5c2ee09f1267d7721c05e87910b1d4288` | [Zenodo](https://zenodo.org/records/25816711/files/Jung_2026_finite-free-young-root-gap.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `raw`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `FiniteFreeYoung.lean`: `'FiniteFreeYoung.thm4_cubic_convolution_separation_witness' does not depend on any axioms`
- `verify_finite_free_young.c` (-O0, -O3): `THM4_SEPARATION_WITNESSES: heatflow_dg1=-33/56 cubic_g2sq=38<49 l2sq=49/608 PASS`
- `verify_finite_free_young.py` (-ISB, -ISBO): `THM4B_CUBIC_SEPARATION: g2_sq=38<49 span_sq=152>64 l2_sq_ratio=49/608`
- `verify_majorization_and_hp.py` (-ISB, -ISBO): `PASS HP_N7_PASS l2_0=180722713541/38451942586764 chain_verified=(ub300<919/10^6<9199/10^7<lb450<l2_0) HP_N4_PASS l2_0=20`
- `verify_stability_and_equality.py` (-ISB, -ISBO): `STABILITY_CHECKS=76 SHARP_N2=16 JENSEN_EQ=40 STRICT_M=67 CUBIC_DISC=84 DEG2=72`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25816711](https://doi.org/10.5281/zenodo.25816711) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25797017](https://doi.org/10.5281/zenodo.25797017) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651256](https://doi.org/10.5281/zenodo.25651256) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616709](https://doi.org/10.5281/zenodo.25616709) |

## Cite

```bibtex
@misc{jung25616708,
  author = {Jung, Henry Chan},
  title = {Finite Free Young Inequalities for Root-Gap Densities: Heat Flow, Cubics, and All-Degree Span Bounds},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816711}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
