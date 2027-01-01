# Two-Sided Morse Perfection on Discrete Two-Torus Cubical Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25776960](https://doi.org/10.5281/zenodo.25776960) · [All versions: 10.5281/zenodo.25315567](https://doi.org/10.5281/zenodo.25315567) · [Zenodo record](https://zenodo.org/records/25776960)

**Keywords:** cubical persistent homology, 2-torus graph Laplacians, Q vs F2 perfection, Davis-Kahan certification, discrete torus, cubical complexes, Q-torsion, F2-perfection, dihedral symmetry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On seven perturbed m × k grids (4 × 3, 5 × 3, 5 × 4, 6 × 3, 6 × 4, 6 × 5, 7 × 3; integer edge weights in [9911, 10149], ratio ≈ 1.024), the discrete Klein bottle K_(m, k) has ∑_(r)β_(r)(ℚ) = 2 < 4, hence 0/133 ℚ-two-sided perfect eigenmodes, while 23 certified witnesses (agreeing with 23/133 by enumeration) are 𝔽₂-two-sided perfect, and its non-orientable half-twist seam breaks commutation with the uniform vertical cyclic shift S_(i). Here we relax the non-orientable seam (i, k) ∼ (m − 1 − i, 0) to the orientable periodic seam (i, k) ∼ (i, 0), yielding the boundaryless discrete 2-torus T_(m, k) = C_(m)▫C_(k) (m, k ≥ 3). Three structural results follow. First, orientable seam restoration restores full D_(m) × D_(k) dihedral symmetry (S_(i), S_(j), τ_(i), τ_(j) all commute with L₀^(Torus)), decomposing L₀^(Torus) = L(C_(m)) ⊗ I_(k) + I_(m) ⊗ L(C_(k)) with exact separable Fourier eigenvalues. Second, because T_(m, k) is closed and orientable (∂T_(m, k) = ∅, χ = 0, H₁(T_(m, k); ℤ) ≅ ℤ² torsion-free), β₀ = 1, β₁ = 2, and β₂ = 1 coincide over ℚ and 𝔽₂; consequently, an injective profile f: V(T_(m, k)) → ℝ is ℚ-two-sided perfect if and only if it is 𝔽₂-two-sided perfect, if and only if c₀(f) = c₂(f) = c₀(−f) = c₂(−f) = 1. Third, exact rational LDL^(T) inertia brackets and Davis–Kahan ordering bounds certify 17 ℚ- and 𝔽₂-two-sided perfect eigenmodes (3, 3, 3, 2, 1, 2, 3 respectively) among the 133 nonconstant modes on T_(m, k), alongside certified witnesses on all four comparison surfaces computed on the same archived weight arrays with absent edges deleted (Neumann 9, cylinder 9, Möbius 14, Klein 23 over 𝔽₂; Klein 0 over ℚ by the Euler–Morse bound and ∑_(r)β_(r)(ℚ) = 2). Exact totals (17/133, 9/133, 9/133, 14/133, 23/133) agree with uncertified floating-point enumeration of all modes; exact negative certificates for the remaining 593 modes are open (see Open Questions). All 72 certified positive witness modes are verified by evidence/verify.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_orientable-seam-restoration-torsion-free-q.pdf |  | `19b9077102f66271c8b5edcff9ac02facc1faa77c3619cda1325285c0b55aa06` | [Zenodo](https://zenodo.org/records/25776960/files/Jung_2026_orientable-seam-restoration-torsion-free-q.pdf?download=1) |
| orientable-seam-restoration-torsion-free-q-reproduction-1.0.6.zip |  | `1063000ceb3d45e17833fd801ac17051ccd73e22a1f3ba0fe428e6178eea6ec5` | [Zenodo](https://zenodo.org/records/25776960/files/orientable-seam-restoration-torsion-free-q-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `evidence`, `torus-qf2-perfection-1.0.0.tex`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25776960](https://doi.org/10.5281/zenodo.25776960) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25744720](https://doi.org/10.5281/zenodo.25744720) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25700977](https://doi.org/10.5281/zenodo.25700977) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25679908](https://doi.org/10.5281/zenodo.25679908) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673074](https://doi.org/10.5281/zenodo.25673074) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654227](https://doi.org/10.5281/zenodo.25654227) |

## Cite

```bibtex
@misc{jung25315567,
  author = {Jung, Henry Chan},
  title = {Two-Sided Morse Perfection on Discrete Two-Torus Cubical Grids},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25776960}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
