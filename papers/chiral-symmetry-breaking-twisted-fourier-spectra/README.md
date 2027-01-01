# Twist-Modulated Q = F2 Perfection on Dehn-Twisted Discrete 2-Tori

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25698674](https://doi.org/10.5281/zenodo.25698674) · [All versions: 10.5281/zenodo.25315646](https://doi.org/10.5281/zenodo.25315646) · [Zenodo record](https://zenodo.org/records/25698674)

**Keywords:** cubical persistent homology, Dehn-twisted 2-torus, Q vs F2 perfection, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior analysis of untwisted discrete 2-torus cubical grids T_(m, k) = C_(m)▫C_(k) established that orientable seam restoration eliminates the ℚ-torsion obstruction of Klein-bottle grids (β₂(ℚ) = β₂(𝔽₂) = 1), restores full D_(m) × D_(k) dihedral symmetry on the unit-weight Laplacian L₀(T_(m, k; 0)), and certifies 17/133 ℚ = 𝔽₂-two-sided perfect eigenmodes across seven perturbed m × k grids (4 × 3 through 7 × 3, integer edge weights in [9911, 10149]). Here we relax the untwisted periodic gluing (i, k) ∼ (i, 0) to a Dehn-twisted orientable gluing (i, k) ∼ ((i + s) mod m, 0) for integer twist s ∈ {0, 1, …, m − 1}, yielding the twisted discrete 2-torus T_(m, k; s). Three structural results follow. First, we prove a sharp symmetry dichotomy for L₀(T_(m, k; s)): the vertical shift S_(i), the twisted glide shift S_(j)^((s)) satisfying (S_(j)^((s)))^(k) = S_(i)^(s), and central inversion ι(i, j) = (m − 1 − i, k − 1 − j) commute with L₀(T_(m, k; s)) for every s, yielding the complete twisted Fourier spectrum λ_(a, b)^((s)) = 4sin²(πa/m) + 4sin²(π(bm + sa)/(mk)), whereas the axial reflections τ_(i), τ_(j) commute with L₀(T_(m, k; s)) if and only if 2s ≡ 0 (mod m). Second, because T_(m, k; s) remains closed, orientable, and torsion-free (β₀ = 1, β₁ = 2, β₂ = 1) for every s, an injective profile f is F-two-sided perfect (lower-star Morse vector (1, 2, 1) for both f and −f) over ℚ if and only if it is over 𝔽₂, if and only if c₀(f) = c₂(f) = c₀(−f) = c₂(−f) = 1 under the V-construction (c₀ using the 4 axial edge neighbors, c₂ using all 8 neighbors). Third, exact rational LDL^(T) inertia brackets and Davis–Kahan ordering bounds on the identical seven perturbed grids certify at least 21/133 two-sided perfect modes at unit twist (4, 2, 3, 3, 2, 3, 4) and at least 27/133 at the half-period (floor) twist s^(*) = ⌊m/2⌋ (6, 2, 4, 4, 3, 6, 2), compared with 17/133 untwisted; the gain is in the total and is not monotone grid by grid. An auxiliary numerical sweep over all s ∈ {0, …, m − 1} reproduces 17, 21, 27 without certifying an exact-rational upper bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| chiral-symmetry-breaking-twisted-fourier-spectra-reproduction-1.0.3.zip |  | `e0319122c8a747dc9fbadd16aed81ef28ccb50844629aa29a0ed036ed9da1a33` | [Zenodo](https://zenodo.org/records/25698674/files/chiral-symmetry-breaking-twisted-fourier-spectra-reproduction-1.0.3.zip?download=1) |
| Jung_2026_chiral-symmetry-breaking-twisted-fourier-spectra.pdf |  | `5162a7e6d35fcce537490b032286c193c903ae5f5c886bddd3e316cb970f2e83` | [Zenodo](https://zenodo.org/records/25698674/files/Jung_2026_chiral-symmetry-breaking-twisted-fourier-spectra.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `evidence`, `twisted-torus-perfection-1.0.0.tex`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25698674](https://doi.org/10.5281/zenodo.25698674) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673878](https://doi.org/10.5281/zenodo.25673878) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654329](https://doi.org/10.5281/zenodo.25654329) |

## Cite

```bibtex
@misc{jung25315646,
  author = {Jung, Henry Chan},
  title = {Twist-Modulated Q = F2 Perfection on Dehn-Twisted Discrete 2-Tori},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25698674}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
