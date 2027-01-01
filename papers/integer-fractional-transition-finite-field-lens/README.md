# An Integer-Fractional Transition in Finite-Extent Lens and Centroid Identifiability

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25689536](https://doi.org/10.5281/zenodo.25689536) · [All versions: 10.5281/zenodo.25544379](https://doi.org/10.5281/zenodo.25544379) · [Zenodo record](https://zenodo.org/records/25689536)

**Keywords:** spherical Jeans equation, mass-anisotropy degeneracy, Abel transform, Stieltjes transform, weak gravitational lensing, spectral centroid, identifiability, B2AGI, Transoperability, Theory of Transoperability, ToT, mass--anisotropy degeneracy

## Abstract

For a finite-extent spherical stellar tracer with luminosity profile ν(r) = (1 − r²)^(p) on 0 ≤ r < 1, we prove an exact integer–fractional phase transition in bounded-aperture joint identifiability from weak gravitational lensing, line-of-sight velocity dispersion, and relativistic spectral centroid profiles. First, we establish an exact anisotropy-free Jeans–Abel identity that eliminates both the unknown radial anisotropy profile β(r) and the longitudinal centroid weight b, reducing joint agreement on a central open aperture 0 < R² < y₀ < 1 to A[h](y) = 0. For every positive noninteger exponent p ∉ ℤ, equality of the projected lensing potential (even modulo an unknown additive constant), second velocity moment, and calibrated spectral centroid on (0, y₀) uniquely identifies the interior gravitational potential whenever the exterior potential is fixed up to a constant. The proof analytically continues the Abel-square identity to an exterior Stieltjes transform, whose purely imaginary boundary phase on x > 1 interacts with the noninteger branch factor e^(−iπp) of ν(x + i0) to force a first-order ordinary differential equation eliminated by endpoint logarithmic and decay bounds across all real centroid weights a, arbitrary Jeans anisotropy, and unknown independent systemic offsets. By contrast, every positive integer p = n ≥ 1 admits an infinite-dimensional nullspace realized by positive isotropic phase-space distribution functions; yet every fixed nonzero integer-null witness leaks linearly in |p − n| as p moves away from n. We also establish a separate rigidity mechanism for exponentially tapered finite-extent tracers—via exterior Stieltjes moment vanishing and an exact Pochhammer derivation of the resonance multiplier 1 + (a)/(2)(2m + 3) together with the exact next-order closed form A[h_m+2](y) = (-1)^m (1/2)_m+2(2)/(2m+3) J^m+2B(y) at a = −2/(2m + 3), giving leakage order m + 1 − n generically and m + 2 − n at resonance—and prove identifiability for uncalibrated spectral coefficients (a_(i), b_(i)) against the isotropic harmonic baseline.

Open question. Non-polynomial positive analytic factors: Theorem (in the paper) assumes ν(u) = (1 − u)^(p)P(u) with P a real polynomial strictly positive on [0, ∞). Does exterior-cut Stieltjes phase rigidity extend to general non-polynomial real-analytic factors P(u) that remain positive on [0, ∞) but possess infinitely many complex zeros or essential singularities in the upper half-plane?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_integer-fractional-transition-finite-field-lens.pdf |  | `55d9e3964db8875b35daf2d03655a8706c0f7700a1109d6e3837253015692da5` | [Zenodo](https://zenodo.org/records/25689536/files/Jung_2026_integer-fractional-transition-finite-field-lens.pdf?download=1) |
| integer-fractional-transition-finite-field-lens-reproduction-1.0.2.zip |  | `b02b27f6becac2d4e45829b977012c7a77d046a1ac8ceecc965eb770656371f4` | [Zenodo](https://zenodo.org/records/25689536/files/integer-fractional-transition-finite-field-lens-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fractional_tracer_rigidity.py` (-ISB, -ISBO): `  - uncalibrated_and_photometry_controls: 10/10 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25689536](https://doi.org/10.5281/zenodo.25689536) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25675171](https://doi.org/10.5281/zenodo.25675171) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25544380](https://doi.org/10.5281/zenodo.25544380) |

## Cite

```bibtex
@misc{jung25544379,
  author = {Jung, Henry Chan},
  title = {An Integer-Fractional Transition in Finite-Extent Lens and Centroid Identifiability},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25689536}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
