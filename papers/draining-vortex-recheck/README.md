# A Certified Re-Check of the Admissibility Boundary and Curvature Invariant in Nazari (2026)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25669523](https://doi.org/10.5281/zenodo.25669523) · [All versions: 10.5281/zenodo.25617818](https://doi.org/10.5281/zenodo.25617818) · [Zenodo record](https://zenodo.org/records/25669523)

**Keywords:** shallow water equations, draining vortex, transcritical flow, sonic horizon, Sturm sequence, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present a short certified re-check of the algebraic relations governing the transcritical draining-vortex solutions of the two-dimensional nonlinear shallow water equations introduced by Nazari (arXiv:2612.29918v1, 18 Dec 2026). All solution families, the cubic discriminant and double root, the ergosurface condition h = 2H/3, the Manning-friction cancellation, and the constant-discharge no-go belong to Nazari (2026), and the hydraulic-jump head loss is Bélanger’s classical formula. This note establishes four exact sharpenings and clarifications: (1) under the change of variable x = ρ/(1 − ρ), the admissibility boundary relation Eq. (10) factors as ξ³(A(ξ)x² + B(ξ)x + C(ξ)) = 0 with exact discriminant B² − 4AC = 4ξ²Q_(D)(ξ); (2) Eq. (10) is algebraically equivalent to the dry-edge condition G(r₁) = G(r_(h)) (vanishing radial speed at r₁), a clarification not stated explicitly in the text of Nazari (2026); (3) along the admissibility boundary the normalized horizon position satisfies ξ_(A) < ξ_(h) ≤ ξ_(D), with _A = (25-√(65))/28 ≈ 0.6049 and ξ_(D) ≈ 0.7464 the unique root of Q_(D) in (0, 1) (Sturm-certified), and two distinct boundary values of ρ occur precisely for ξ_(h) ∈ (ξ_(C), ξ_(D)), _C = (45-√(105))/48 ≈ 0.7240, around the turning point ρ ≈ 0.178; and (4) for any smooth discharge profile, r_(h)²G^(″)(r_(h))/(gh_(*)) = −K/3 with K = R₁² − 5R₁ − 3R₂ + 4, giving κ² = c_(h)²K/(4r_(h)²) when K > 0, and K > 0 holds at every point of the admissibility boundary. This note does not address the paper’s open stability survey across the admissible region.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| draining-vortex-recheck-reproduction-1.0.4.zip |  | `a6d4dc8f5dcf97e17416fda2dd36a169a2cc9708649ed64eb5095b430760e193` | [Zenodo](https://zenodo.org/records/25669523/files/draining-vortex-recheck-reproduction-1.0.4.zip?download=1) |
| Jung_2026_draining-vortex-recheck.pdf |  | `8fb191c2715faecf62bb853b48a5195fbfffd0f23dabe93b9ee9ad8977f1ba82` | [Zenodo](https://zenodo.org/records/25669523/files/Jung_2026_draining-vortex-recheck.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `DrainingVortexAlgebra.lean`: `'DrainingVortexAlgebra.thm4_point_values_and_fold_witness' does not depend on any axioms`
- `check_independent_draining_vortex.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`
- `draining_vortex_verifier.py` (-ISB, -ISBO): `BODY_SHA256: f65b2418619dcac09b008ab35e3c317dad316ba3cd68c697cefefb9a3ad146dc`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25669523](https://doi.org/10.5281/zenodo.25669523) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25639484](https://doi.org/10.5281/zenodo.25639484) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25634894](https://doi.org/10.5281/zenodo.25634894) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631884](https://doi.org/10.5281/zenodo.25631884) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617819](https://doi.org/10.5281/zenodo.25617819) |

## Cite

```bibtex
@misc{jung25617818,
  author = {Jung, Henry Chan},
  title = {A Certified Re-Check of the Admissibility Boundary and Curvature Invariant in Nazari (2026)},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669523}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
