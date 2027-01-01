# All-degree jump-energy identities, three-mode variance defects, and minimal-state rate obstructions for reversible Markov chains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-23 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25552195](https://doi.org/10.5281/zenodo.25552195) · [All versions: 10.5281/zenodo.25552194](https://doi.org/10.5281/zenodo.25552194) · [Zenodo record](https://zenodo.org/records/25552195)

**Keywords:** reversible Markov chains, relaxation modes, Dirichlet forms, jump-energy identities, Wright-Fisher diffusion, Hahn birth-death chains, Haar wavelets, B2AGI, Transoperability, Theory of Transoperability, ToT, Wright--Fisher diffusion, Hahn birth--death chains

## Abstract

Murad Aznagulov (arXiv:2611.27406v1, November 2026) established sharp state-complexity bounds for finite reversible Markov chains reproducing two exact relaxation modes via a planar quartic jump-energy identity, and asked in the fourth unnumbered open-problem bullet of his Conclusion whether a similar identity controls three or more exact modes and higher dimensions. We resolve this multimode and higher-dimension axis through a unified bundle of three exact results. First, for every integer degree m ≥ 2 and every finite reversible chain, the functional m²ℰ(u, u^(2m − 1)) − (2m − 1)ℰ(u^(m), u^(m)) equals a nonnegative sum of edge jump energies 2^2-2m∑_r=1^m-1 C_m,r∑_i<j J_ij(u_j-u_i)^2r+2(u_i+u_j)^2m-2-2r with explicit integers C_(m, r) > 0 proved unconditionally for all m ≥ 2 and 1 ≤ r ≤ m − 1, vanishing identically for every one-dimensional diffusion and obeying a universal cut-force lower bound W_(2m) ≥ 4^(m − 1)A^(m)/(N − 1)^(2m − 2). Second, on the three-mode Wright–Fisher moment curve with rates (1, ρ, 3ρ − 3) (ρ > 2), the m = 3 identity yields an exact strictly positive defect formula (5σ - 9)(C_cont - Var_p(u^3 - c_3 u)) = 4(c_3^cont + c_3)3 - 4 W_4 + (1)/(4)W_6 + (15)/(4)W_4,2 > 0, proving that no finite chain attains the continuum third-mode variance and establishing an explicit O(N⁻²) lower bound realized by discrete Hahn birth–death chains. Third, extending minimal (d + 1)-state exactness to arbitrary d ≥ 2, independent all-rate admissibility (λ₂, …, λ_(d) ≥ λ₁ > 0 independently) holds if and only if the d − 1 fast modes have pairwise disjoint two-state supports, which survives at d = 3 (N = 4) via weighted Haar wavelets and is impossible for all d ≥ 4 (with exact spectral ceiling ρ_(max) = 5/3 on the d = 4 uniform Helmert simplex); by contrast, restricting to the monotone cone 0 < λ₁ ≤ … ≤ λ_(d) permits hierarchical binary-tree Haar realizations for d ≥ 4. All finite checks are verified in exact rational arithmetic, and the unconditional all-m positivity and d ≥ 4 obstructions are accompanied by a standalone Lean 4 formalization.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_multimode-reversible-chains.pdf](Jung_2026_multimode-reversible-chains.pdf) | 152,551 | `61ebc82ddf7781f082b2f070883fd3f36bb864de36b23c21d14a2106d3912724` | [Zenodo](https://zenodo.org/records/25552195/files/Jung_2026_multimode-reversible-chains.pdf?download=1) |
| multimode-reversible-chains-reproduction-1.0.0.zip | 173,131 | `b20039eb214c126c897ea1d16c7fe5b9b135115569aaa4c404b8be4f01d7e03d` | [Zenodo](https://zenodo.org/records/25552195/files/multimode-reversible-chains-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MultimodeReversibleChains.lean`: `'MultimodeReversibleChains.thm4b_d4_helmert_ceiling_5_over_3' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_multimode_reversible_chains.py` (-ISB, -ISBO): `MULTIMODE_VERIFIER_PASS thm1=(poly_m2_to_6=exact,cmr_pos=190/190) thm2=(cont_zero=6/6,hahn_chains=10/10) thm3=(haar_d3=7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25552195](https://doi.org/10.5281/zenodo.25552195) |

## Cite

```bibtex
@misc{jung25552194,
  author = {Jung, Henry Chan},
  title = {All-degree jump-energy identities, three-mode variance defects, and minimal-state rate obstructions for reversible Markov chains},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25552195}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
