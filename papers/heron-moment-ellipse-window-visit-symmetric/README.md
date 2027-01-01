# Heron Moment-Ellipse Window-Visit and Symmetric-Apex Moment Box for Three-Body Orbits

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25825035](https://doi.org/10.5281/zenodo.25825035) · [All versions: 10.5281/zenodo.25825034](https://doi.org/10.5281/zenodo.25825034) · [Zenodo record](https://zenodo.org/records/25825035)

**Keywords:** planar three-body problem, moment box, Heron discriminant, Riccati equation, syzygy time bound, unequal masses, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend Alexei Tsygvintsev’s moment-box theorem for the planar three-body problem (arXiv:2612.45249v1, December 28, 2026; subjects math.DS, math-ph) from equal masses (1, 1, 1) and Newtonian gravity (α = 1) to arbitrary positive masses (m₁, m₂, m₃) ∈ ℝ_(> 0)³ (M = m₁ + m₂ + m₃) and attractive power-law potentials r^(−α) (α > 0) with conserved total angular momentum k = a + b + c > 0. All dynamical results assume complete (t ∈ ℝ), collision-free (r_(ij)(t) > 0), bounded (r_(ij)(t) ≤ R) planar orbits (in the strong-force regime α ≥ 2, completeness explicitly excludes finite-time collision and escape singularities). We prove: (1) the arbitrary-mass closed scalar Riccati system across all three mass-weighted channels and the exact Heron moment-ellipse projection theorem (including the dimensionally consistent Lagrange equilateral value Q_(m) = −3(m₁m₂m₃)²(m₁m₂ + m₂m₃ + m₃m₁)⁻²k² < 0); (2) a universal window-visit theorem asserting periodic entry into ℰ_(m) (and into the equal-mass inscribed disk) in every window of length π R^(α+2)/2/√(M), not global invariance; (3) the moment box 0 < L_2(t) < (2m)/(2m+m_2)k, periodic extrema curve β_(k)^((m, m₂))(τ), and syzygy time bound π R^(α+2)/2/√(2m+m_2) strictly on the symmetric-apex channel L₂ = b for all symmetric triples (m, m₂, m); and (4) an exact necessary-and-sufficient dichotomy for universal lower-boundary (b = 0) critical-point trapping on L₂ = b over all (a, x, y) with 0 < y < 4x, holding if and only if m₁ = m₃.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_heron-moment-ellipse-window-visit-symmetric.pdf |  | `ab80ade7ed023f5cf6352110d399e64b65a5ca948472e80194fff28c9f78a22e` | [Zenodo](https://zenodo.org/records/25825035/files/Jung_2026_heron-moment-ellipse-window-visit-symmetric.pdf?download=1) |
| heron-moment-ellipse-window-visit-symmetric-reproduction-1.0.0.zip |  | `1d69884500d7fe7243b9b5c922338d332119b5e91a79715d7bf860b2a3650940` | [Zenodo](https://zenodo.org/records/25825035/files/heron-moment-ellipse-window-visit-symmetric-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_three_body_moment_box_masses.c` (-O0, -O3): `ALL_PASS_TSYG_2612_45249`
- `verify_three_body_moment_box_masses.lean`: ` Quot.sound]`
- `verify_three_body_moment_box_masses.py` (-ISB, -ISBO): `ALL_PASS_TSYG_2612_45249`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825035](https://doi.org/10.5281/zenodo.25825035) |

## Cite

```bibtex
@misc{jung25825034,
  author = {Jung, Henry Chan},
  title = {Heron Moment-Ellipse Window-Visit and Symmetric-Apex Moment Box for Three-Body Orbits},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825035}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
