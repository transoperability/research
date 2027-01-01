# Exact Rational Bounds for Macromolecular Dispersity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25829632](https://doi.org/10.5281/zenodo.25829632) · [All versions: 10.5281/zenodo.25141130](https://doi.org/10.5281/zenodo.25141130) · [Zenodo record](https://zenodo.org/records/25829632)

**Keywords:** macromolecular dispersity, Schulz-Zimm distribution, Kantorovich inequality, Mark-Houwink-Sakurada, random chain scission, B2AGI, Transoperability, Theory of Transoperability, ToT, Schulz--Zimm distribution, Mark--Houwink--Sakurada

## Abstract

Grounded in Hermann Staudinger’s macromolecular framework (1953 Nobel Lecture) and Bruno H. Zimm’s light-scattering distribution theory (1948), we establish eight closed-form theorems for real-valued macromolecular models, paired with certified rational (ℚ) brackets and a pure-rational verification suite, governing polymer dispersity, viscometric averaging, and chain degradation. First, for the Schulz–Zimm distribution of shape index k > 0, we prove the universal rational moment-coupling laws M_z/M_w = 2 - 1/ and M_z+1/M_z = (3-2)/(2-1) together with the strict sum-of-squares (SOS) contraction - M_z/M_w = (-1)^2/ = 1/(k(k+1)) > 0. Second, for binary blends of chain-length ratio r = M₂/M₁ > 1, we prove the global SOS dispersity ceiling _max(r) = (r+1)^2/(4r) attained uniquely at equal weight fractions w₁ = w₂ = 1/2 (p^(*) = 1/(r + 1)). Third, for arbitrary bounded number-drawn molar-mass distributions 0 < a ≤ X ≤ b, we prove the interior-probability tightening ≤ s^2/[4(ab + p_int c)] and p_int ≤ [s^2/(4) - ab]/c (where s = a + b, 0 < δ ≤ (b − a)/2, p_(int) = ℙ(a + δ ≤ X ≤ b − δ), and c = δ(b − a − δ)) with universal attainment among probability measures supported on [a, b] for every p_(int) ∈ [0, 1]. Fourth and fifth, for Mark–Houwink–Sakurada viscometry [η] = KM^(a), we prove the discrete SOS ordering M_(n) < M_(v)(1/2) < M_(w) = M_(v)(1), certify the theta-solvent Flory–Schulz ratio M_(v)(1/2)/M_(n) = 9π/16 ∈ (2997/1696, 3195/1808), and resolve good-solvent exponents a ∈ {3/4, 4/5} via Wendel’s Gamma inequality, proving M_(v)(3/4)/M_(n) ∈ (471/250,377/200) and M_(v)(4/5)/M_(n) ∈ (1907/1000, 1909/1000). Sixth and seventh, for random main-chain scission at dose s > 0, we prove 2 - (s) > 0, '(s) > 0, and (1) = 4/e ∈ (17280/11743, 2880/1957) for monodisperse chains, and derive the exact polydisperse Schulz–Zimm relaxation law (s;k) = (2(1+s))/(s^2)(s - 1 + (1+s/k)^-k), proving Flory–Schulz (k = 1) is the exact scission fixed point (s;1) 2 separating upward relaxation (k > 1) from downward relaxation (0 < k < 1). Eighth, we prove strict dose monotonicity sgn(_s(s;k))=sgn(k-1) for all s > 0 alongside the certified super-Flory bracket (1;1/2)∈(224/97,612/265). Keywords: macromolecular dispersity, Schulz–Zimm distribution, Kantorovich inequality, Mark–Houwink–Sakurada, random chain scission, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. What is the optimal margin trade-off in the interior-probability tightening of Theorem (in the paper), given that c = δ(b − a − δ) peaks at δ = (b − a)/2 while p_(int) shrinks to the midpoint probability?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_macromolecular-dispersity.pdf |  | `8b3266c1ed093e2886a94d9c1329179a1e576895f6d5ef36448df6973192ac91` | [Zenodo](https://zenodo.org/records/25829632/files/Jung_2026_macromolecular-dispersity.pdf?download=1) |
| macromolecular-dispersity-reproduction-1.0.5.zip |  | `3d5c66a56646438de0f14e495443ba4a3eb95ca6c59168b1e81d4f77e58a7dee` | [Zenodo](https://zenodo.org/records/25829632/files/macromolecular-dispersity-reproduction-1.0.5.zip?download=1) |

## Machine check before release

- `verify_bounds.py` (-ISB, -ISBO): `ALL 12 GATES PASSED (exact rational arithmetic; interior_cases=112; eq_family_cases=63; poly_cases=5; mono_cases=20; ast`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25829632](https://doi.org/10.5281/zenodo.25829632) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25679955](https://doi.org/10.5281/zenodo.25679955) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25673620](https://doi.org/10.5281/zenodo.25673620) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25659471](https://doi.org/10.5281/zenodo.25659471) |
| 1.0.0 | 2026-12-13 | [10.5281/zenodo.25141131](https://doi.org/10.5281/zenodo.25141131) |

## Cite

```bibtex
@misc{jung25141130,
  author = {Jung, Henry Chan},
  title = {Exact Rational Bounds for Macromolecular Dispersity},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25829632}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
