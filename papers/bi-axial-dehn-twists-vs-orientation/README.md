# Bi-Axial Dehn Twists and Point Inversion in 3D Torus Complexes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25725678](https://doi.org/10.5281/zenodo.25725678) · [All versions: 10.5281/zenodo.25315725](https://doi.org/10.5281/zenodo.25315725) · [Zenodo record](https://zenodo.org/records/25725678)

**Keywords:** 3D mapping torus, bi-axial Dehn twist, point inversion, Z/2Z torsion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work on 3-dimensional twisted torus cubical complexes showed that a single-axis half-period Dehn twist T_(m, k)×_((⌊m/2⌋, 0))C₃ raises certified ℚ- and 𝔽₂-3D-perfect (1, 3, 3, 1) eigenmodes from 10/191 to 15/191, whereas the single-axis reflection τ(i, j) = (m − 1 − i, j) introduces ℤ/2ℤ-torsion (β₃(ℚ) = 0 vs. β₃(𝔽₂) = 1) and forbids ℚ-3D-perfection (0/191). Here we compare coupled bi-axial 3D Dehn twists T_(m, k)×_((s_(i), s_(j)))C₃ with the orientation-preserving point inversion σ(i, j) = (m − 1 − i, k − 1 − j) across the same four perturbed base grids (4 × 3 through 6 × 3,191 nonconstant modes, w_(z)^(base) = 1000). First, using exact rational LDL^(⊤) inertia brackets and the scale-invariant Davis–Kahan ordering bound 8∥Lv − μv∥₂² < γ₀²d_(min)(v)², we certify 13/191 ℚ- and 𝔽₂-3D-perfect modes (6, 1, 2, 4) under (s_(i), s_(j)) = (⌊m/2⌋, ⌊k/2⌋) and 13/191 𝔽₂-3D-perfect modes (2, 5, 3, 3) under σ (WITNESS_SHA16=de8afd280311de08). Second, we prove a closed-form det (ϕ_(*))-homology formula via the Wang sequence for any cellular automorphism ϕ of the square grid on T_(m, k): σ (det = +1) restores β₃(ℚ) = β₃(𝔽₂) = 1, yet σ_(*) = −I on H₁(T²) yields β(ℚ) = (1, 1, 1, 1) and β(𝔽₂) = (1, 3, 3, 1). The archived floating-point scan (evidence/scan.py) of all 191 modes finds no additional (1, 3, 3, 1) or (1, 1, 1, 1) modes for these seams, while shifted point inversion σ_((⌊m/2⌋, 0)) drops to 8/191, uniform shifts (0, 1), (1, 1) give 15/191, the common shift (5, 3) (reduced modulo (m, k)) reaches 16/191, and grid-by-grid shifts reach 18/191.

Open question. Can the 16/191 common-shift and 18/191 grid-by-grid 𝔽₂-3D-perfect scan totals be certified under (in the paper), and which arithmetic properties of (m, k) and (s_(i), s_(j)) govern the count? Start here. Run python3 -I -B evidence/scan.py to inspect the counts and minimum eigenvalue gaps for sigma_5_3 and sigma_per_grid_max, then generate 10¹⁵-scaled integer witnesses for verification by evidence/verify.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bi-axial-dehn-twists-vs-orientation-reproduction-1.0.3.zip |  | `5abbc2fa2886aaf726280ef5a39367a23d5c1db9ee941bb277f9451ff93008a2` | [Zenodo](https://zenodo.org/records/25725678/files/bi-axial-dehn-twists-vs-orientation-reproduction-1.0.3.zip?download=1) |
| Jung_2026_bi-axial-dehn-twists-vs-orientation.pdf |  | `075d113c6816b21a5ff7c56e856267960d37631afa14b1b60d0ce73a25e988d7` | [Zenodo](https://zenodo.org/records/25725678/files/Jung_2026_bi-axial-dehn-twists-vs-orientation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `biaxial-inversion-3d-perfection-1.0.0.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `scan.py` (-IB, -IBO): `sigma_per_grid_max: 1331=[4, 5, 5, 4] total=18 | 1111=[0, 0, 0, 0] total=0 | min_gap=14.17`
- `verify.py` (-IB, -IBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25725678](https://doi.org/10.5281/zenodo.25725678) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673534](https://doi.org/10.5281/zenodo.25673534) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654189](https://doi.org/10.5281/zenodo.25654189) |

## Cite

```bibtex
@misc{jung25315725,
  author = {Jung, Henry Chan},
  title = {Bi-Axial Dehn Twists and Point Inversion in 3D Torus Complexes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725678}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
