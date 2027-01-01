# Recovering an Absolute Lens Distance from Four Finite Stellar Annuli

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25556602](https://doi.org/10.5281/zenodo.25556602) · [All versions: 10.5281/zenodo.25543671](https://doi.org/10.5281/zenodo.25543671) · [Zenodo record](https://zenodo.org/records/25556602)

**Keywords:** gravitational lensing, time-delay cosmography, angular diameter distance, spherical Jeans equation, Gaussian PSF, total positivity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Once a calibrated gravitational lens inversion fixes the physical mass profile as a function of angular radius, recovering an absolute angular-diameter distance D_(A) to the deflector breaks the remaining cosmological distance homology. In a spherical Plummer lens with unknown systemic velocity, unknown velocity anisotropy, and two unknown radius-independent weak-field relativistic line-response coefficients (a, b), we derive an exact linear four-annulus distance identifiability criterion G_(ν) ∉ span {Σ, P, J_(ν)} requiring only line-of-sight stellar spectra. For the positive mixed isotropic and Osipkov–Merritt equilibrium tracer ν = Ψ⁵ + Ψ⁷, we prove that every ordered disjoint quadruple of finite detector annuli recovers D_(A) (together with a and b) with strict determinantal sign, and that strict total positivity of the circular Gaussian spatial point-spread function kernel I₀(Rr/σ²) preserves full rank for every finite width σ > 0. For general two-power mixtures ν = AΨ^(m) + BΨ^(m + 2) (m > 3), we identify the sharp uniform-rank threshold c₂/c₁ ≤ 5, while pure single-power tracers ν = Ψ^(2n) suffer an exact proportionality degeneracy G_(ν) = 2(2n + 1)J_(ν). Conversely, we prove that three finite annuli genuinely fail: zero-density signed distribution modes dominated by the positive isotropic baseline hold all three projected velocity-dispersion records fixed across a small distance shift while refitting (C, a, b) matches all three spectral centroids identically, even under local flat-ΛCDM background changes.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_recovering-absolute-lens-distance-from-four.pdf |  | `9ec6d3bfac4e3bb58f5a0f493184b6f261228a1e8a4225dea3af65487f44136d` | [Zenodo](https://zenodo.org/records/25556602/files/Jung_2026_recovering-absolute-lens-distance-from-four.pdf?download=1) |
| recovering-absolute-lens-distance-from-four-reproduction-1.0.2.zip |  | `2dc0570d37731d35e05841be96f1f3e5e9cb950dcfd845acecb3bfe6ea883893` | [Zenodo](https://zenodo.org/records/25556602/files/recovering-absolute-lens-distance-from-four-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_finite_annular_distance.py` (-ISB, -ISBO): `PROP2_BOUNDARY_PASS open_points=63 endpoint_zero=True supercritical_flip=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25556602](https://doi.org/10.5281/zenodo.25556602) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25556363](https://doi.org/10.5281/zenodo.25556363) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25543672](https://doi.org/10.5281/zenodo.25543672) |

## Cite

```bibtex
@misc{jung25543671,
  author = {Jung, Henry Chan},
  title = {Recovering an Absolute Lens Distance from Four Finite Stellar Annuli},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25556602}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
