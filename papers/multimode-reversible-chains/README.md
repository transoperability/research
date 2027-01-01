# Jump-energy identities and minimal state counts for reversible Markov chains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25832700](https://doi.org/10.5281/zenodo.25832700) · [All versions: 10.5281/zenodo.25552194](https://doi.org/10.5281/zenodo.25552194) · [Zenodo record](https://zenodo.org/records/25832700)

**Keywords:** reversible Markov chains, relaxation modes, Dirichlet forms, jump-energy identities, Wright-Fisher diffusion, Hahn birth-death chains, Haar wavelets, B2AGI, Transoperability, Theory of Transoperability, ToT, Wright--Fisher diffusion, Hahn birth--death chains

## Abstract

Murad Aznagulov (arXiv:2611.27406v1, November 2026) established sharp state-complexity bounds for finite reversible Markov chains reproducing two exact relaxation modes via a planar quartic jump-energy identity, and asked in the fourth unnumbered open-problem bullet of his Conclusion whether a similar identity controls three or more exact modes and higher dimensions. We answer it for three modes on the Wright–Fisher moment curve and give related exact results in higher dimensions; four or more exact modes are not treated here. First, for every integer degree m ≥ 2 and every finite reversible chain, the functional m²ℰ(u, u^(2m − 1)) − (2m − 1)ℰ(u^(m), u^(m)) equals a nonnegative sum of edge jump energies 2^2-2m∑_r=1^m-1 C_m,r∑_i<j J_ij(u_j-u_i)^2r+2(u_i+u_j)^2m-2-2r with explicit integers C_(m, r) > 0 proved unconditionally for all m ≥ 2 and 1 ≤ r ≤ m − 1, vanishing identically for every one-dimensional diffusion. If moreover u is an exact rate-1 eigenmode (Qu = −u) on N states with A:= 𝔼_(p)[u²] > 0, then it obeys the cut-force lower bound W_(2m) ≥ 4^(m − 1)A^(m)/(N − 1)^(2m − 2). Second, on the three-mode Wright–Fisher moment curve with rates (1, ρ, σ) where σ:= 3ρ − 3 (ρ > 2), the m = 3 identity yields an exact strictly positive defect formula (5σ - 9)(C_cont - Var_p(u^3 - c_3 u)) = 4(c_3^cont + c_3)3 - 4 W_4 + (1)/(4)W_6 + (15)/(4)W_4,2 > 0, proving that no finite chain attains the continuum third-mode variance and establishing an explicit Ω(N⁻²) lower bound matched up to explicit constants (Θ(N⁻²)) by discrete Hahn birth–death chains. Third, extending minimal (d + 1)-state exactness to arbitrary d ≥ 2, independent all-rate admissibility (λ₂, …, λ_(d) ≥ λ₁ > 0 independently) holds if and only if the d − 1 fast modes have pairwise disjoint two-state supports, which survives at d = 3 (N = 4) via weighted Haar wavelets and is impossible for all d ≥ 4 (with exact spectral ceiling ρ_(max) = 5/3 on the d = 4 uniform Helmert simplex); by contrast, restricting to the monotone cone 0 < λ₁ ≤ … ≤ λ_(d) permits hierarchical binary-tree Haar (Soules-basis) realizations, a classical construction, for every d ≥ 2 and every strictly positive stationary distribution p, while independent all-rate admissibility is restored at N = 2(d − 1) states for every d ≥ 3, yielding the exact minimum state count N_(min)(d) = 2d − 2 for every d ≥ 3. All finite checks are verified in exact rational arithmetic, and the unconditional all-m positivity, low-degree edgewise identities (m = 2, 3, 4), and arithmetic counting steps of the d ≥ 4 obstructions are accompanied by a standalone Lean 4 formalization.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_multimode-reversible-chains.pdf |  | `f8c5645edd3ff2566ccdbfd36098dd3a281836f3c6cfb9f69cc2353f28b97742` | [Zenodo](https://zenodo.org/records/25832700/files/Jung_2026_multimode-reversible-chains.pdf?download=1) |
| multimode-reversible-chains-reproduction-1.0.6.zip |  | `7c4d6791a7493e94f829f06c5656dff11d8311ddd3ab4fb2de86467815ee30ea` | [Zenodo](https://zenodo.org/records/25832700/files/multimode-reversible-chains-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MultimodeReversibleChains.lean`: `'MultimodeReversibleChains.thm4b_d4_helmert_ceiling_5_over_3' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_multimode_reversible_chains.py` (-ISB, -ISBO): `MULTIMODE_VERIFIER_PASS thm1=(poly_m2_to_7=exact,cmr_pos=190/190) thm2=(cont_zero=6/6,hahn_chains=32/32,hahn_limit=exact`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25832700](https://doi.org/10.5281/zenodo.25832700) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25827617](https://doi.org/10.5281/zenodo.25827617) |
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25818572](https://doi.org/10.5281/zenodo.25818572) |
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25807402](https://doi.org/10.5281/zenodo.25807402) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25800121](https://doi.org/10.5281/zenodo.25800121) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652516](https://doi.org/10.5281/zenodo.25652516) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25552195](https://doi.org/10.5281/zenodo.25552195) |

## Cite

```bibtex
@misc{jung25552194,
  author = {Jung, Henry Chan},
  title = {Jump-energy identities and minimal state counts for reversible Markov chains},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25832700}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
