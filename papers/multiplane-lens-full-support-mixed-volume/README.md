# A transfer matrix for the full-support mixed volume of a multiplane point-mass lens system

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25780707](https://doi.org/10.5281/zenodo.25780707) · [All versions: 10.5281/zenodo.25066068](https://doi.org/10.5281/zenodo.25066068) · [Zenodo record](https://zenodo.org/records/25780707)

**Keywords:** gravitational lensing, multiplane lensing, BKK mixed volume, transfer matrix, tridiagonal matching, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the three-term formulation of the K-plane point-mass gravitational lens recursion (Keeton, Lundberg, and Perry, Eq. (3.9)), clearing denominators in the position and conjugate equations produces a 2K × 2K polynomial system whose isolated roots, counted in (ℂ^(*))^(2K) after a generic translation of the coordinates, bound the number of nondegenerate lensed images. An derived a two-state multiplane Bernstein–Kushnirenko–Khovanskii (BKK) recurrence governed by Q(g) = (smallmatrix1+g^2 & 2g g & 1smallmatrix) (yielding 33 at (2, 2) and 2 ⋅ 3^(K − 1) for unit-mass planes) via a multilinearity argument. Our transfer matrix T(g) = (smallmatrix1+g^2 & g 2g & 1smallmatrix) (introduced in, where the truncated adjacent-plane support deficit was noted and the equivalence had been verified only for K ≤ 5 while general K remained open) is conjugate to An’s matrix via S = diag (1, 2), namely T(g) = SQ(g)S⁻¹ = Q(g)^(T), and produces the same sequence u_K(g_1, …, g_K) ≤ ∑_j=0^K e_j^2 < E_K^2 + O_K^2 (strictly improving Perry’s resultant bound for K ≥ 2 with g_(j) ≥ 1). The contribution of this paper is to give a complete combinatorial proof, via the full-support mixed volume, tridiagonal matchings, and a three-state prefix bijection, of the recurrence devised by An, for every K ≥ 1 and all nonnegative integer mass profiles (g₁, …, g_(K)), and to replay small cases in exact arithmetic. First, we define the full symmetric three-term supports E_(j) = Δ_(j)^(x) + [0, g_(j)e_(w_(j))] and H_(j) = [0, g_(j)e_(x_(j))] + Δ_(j)^(w) in ℝ^(2K) and prove via multilinear expansion, block factorization, and Hall’s marriage theorem with uncrossing that MV_(2K)(E₁, …, E_(K), H₁, …, H_(K)) equals the weighted tridiagonal matching sum M_(K)(g₁, …, g_(K)). Second, we construct an exact three-state prefix bijection proving M_(K)(g₁, …, g_(K)) = u_(K)(g₁, …, g_(K)) for every K ≥ 1. Third, for uniform mass count g ≥ 1, we record the closed-form spectral law in Q(√(g^2+8)) with dominant root λ_+(g) = (1)/(2)(g^2+2+g√(g^2+8)) < g^2+3 and |λ₋(g)| < 1. We also record exact closed-form gap formulas for K = 2, 3, 4 against ∑_j=0^K e_j^2 and Perry’s bound. We emphasize that MV_(2K) = u_(K) is a BKK upper bound on the complexified torus (ℂ^(*))^(2K), not an attainability claim on the physical conjugate slice w_j = x_j (where, at (2, 2), 29 physical images are constructed by Besevic and 31 collinear physical images by, improving the 25-image product construction of Keeton, Lundberg, and Perry, against the 33 BKK bound and Perry’s 41 resultant bound). Exact rational geometric polarization in 4D and 6D and exact subset-pair enumeration for K ≤ 6 confirm selected representative profiles, Table 1 bounds, and negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_multiplane-lens-full-support-mixed-volume.pdf |  | `d62cd51bb0521b2b2e2b90fdc922dee713f9d2d1a187ae4b0febe91776cfeb72` | [Zenodo](https://zenodo.org/records/25780707/files/Jung_2026_multiplane-lens-full-support-mixed-volume.pdf?download=1) |
| multiplane-lens-full-support-mixed-volume-reproduction-1.0.6.zip |  | `d91e11d860b7f33a9d55cbc4ec2bb94afd62ab2feb114318be76d3a2b82ecd04` | [Zenodo](https://zenodo.org/records/25780707/files/multiplane-lens-full-support-mixed-volume-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multiplane_mixed_volume.py` (-ISB, -ISBO): `MULTIPLANE_MIXED_VOLUME_REPLAY_PASS passed=14 failures=0 negative_control=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25780707](https://doi.org/10.5281/zenodo.25780707) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25765195](https://doi.org/10.5281/zenodo.25765195) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648414](https://doi.org/10.5281/zenodo.25648414) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25548405](https://doi.org/10.5281/zenodo.25548405) |

## Cite

```bibtex
@misc{jung25066068,
  author = {Jung, Henry Chan},
  title = {A transfer matrix for the full-support mixed volume of a multiplane point-mass lens system},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25780707}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
