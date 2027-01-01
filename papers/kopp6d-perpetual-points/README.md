# Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness for a ≥ 1/4 and Off-Axis Bifurcation Below a Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25652560](https://doi.org/10.5281/zenodo.25652560) · [All versions: 10.5281/zenodo.25554939](https://doi.org/10.5281/zenodo.25554939) · [Zenodo record](https://zenodo.org/records/25652560)

**Keywords:** perpetual points, 6D hyperchaotic system, hidden attractors, sum of squares, interval arithmetic, saddle-node bifurcation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a recent study of a six-dimensional autonomous hyperchaotic system with hidden attractors derived from Sprott’s time-reversible flow (arXiv:2612.10619v1, Eq. (4) and Section 4.3), M. I. Kopp identified two families of perpetual points (J(x)F(x) = 0, F(x) ≠ 0)—the two-dimensional invariant plane Π = {x₂ = x₅ = x₆ = 0, x₁ + ax₄ = 0} and the on-axis pair P_± = (0, ±√(1-(1+a)/k), 0, 0, 0, 0)—and verified numerically over his working coupling range a ∈ [1.4, 3.6] (main case a = 2, k = 20) that no further perpetual points appear. We establish the exact global picture of perpetual points across all a > 0, k > 0. First, exact algebraic elimination partitions all perpetual points into three mutually exclusive classes and reduces off-axis solutions (x₂ ≠ 0, x₄ ≠ 0) to a single scalar equation R(z; a, k) = 0 in z = kx₃ ≠ 0, coupled to an implicit variable v = 1/(x₄² − 1) ∈ (0, a). Second, we prove unconditionally that for all a ≥ 1/4 and all k > 0, no off-axis perpetual points exist, rigorously certifying Kopp’s finding across his entire parameter range via the explicit rational sum-of-squares floor 416P₁(v, 1/4 + d) ≥ 17 > 0 (also formalized in pure-Init Lean 4). Third, we prove that for every a > 0, k > 0, R(z) diverges to +∞ as z → 0^(±) and linearly as |z| → ∞ (R(z) = (2a(a+2))/(k)|z| + O(1)), and satisfies the strict half-line asymmetry R(−|z|) < R(+|z|); hence roots on each half-line always occur in pairs, the negative-x₃ bifurcation precedes the positive-x₃ bifurcation, and large-|z| outer-branch roots exponentially approach |x_4| ≈ √(1+1/a) and |x_1| ≈ a√(1+1/a). Finally, pure-rational Taylor-interval Intermediate Value Theorem certificates establish that genuine six-dimensional off-axis perpetual points emerge strictly below a threshold a_(c)⁻(k) < 1/4: at least 8 distinct points at (k, a) = (20, 1/10) (including an outer pair matching √(11) to 8–11 digits), at least 8 at (k, a) = (5, 1/10), and at least 4 at (k, a) = (20, 3/20), yielding the rigorous bracket 3/20 < a_(c)⁻(20) < 1/4. All claims concern perpetual points only; no new attractor is claimed. Keywords: perpetual points, 6D hyperchaotic system, hidden attractors, sum of squares, interval arithmetic, saddle-node bifurcation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kopp6d-perpetual-points-reproduction-1.0.1.zip | 157,932 | `35b87008ec7e05f4a0f97413ce6b528224bef1167db70671f13f55715a7fba5b` | [Zenodo](https://zenodo.org/records/25652560/files/kopp6d-perpetual-points-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_kopp6d-perpetual-points.pdf](Jung_2026_kopp6d-perpetual-points.pdf) | 138,658 | `4f9332d14797b14223502b646632563f2a0fd5f14dfe8d7bc75170bf9c2d6771` | [Zenodo](https://zenodo.org/records/25652560/files/Jung_2026_kopp6d-perpetual-points.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Kopp6DPerpetualPoints.lean`: `'Kopp6DPerpetualPoints.thm4_s_equivariance_exact' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_kopp6d_perpetual_points.py` (-ISB, -ISBO): `KOPP6D_VERIFIER_PASS struct=26 sos_grid=150 ivt_roots=(k20_a10:4->8pts,k5_a10:4->8pts,k20_a15:2->4pts)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652560](https://doi.org/10.5281/zenodo.25652560) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25554940](https://doi.org/10.5281/zenodo.25554940) |

## Cite

```bibtex
@misc{jung25554939,
  author = {Jung, Henry Chan},
  title = {Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness for a ≥ 1/4 and Off-Axis Bifurcation Below a Threshold},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25652560}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
