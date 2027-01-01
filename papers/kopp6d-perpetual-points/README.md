# Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness and Off-Axis Bifurcation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25710817](https://doi.org/10.5281/zenodo.25710817) · [All versions: 10.5281/zenodo.25554939](https://doi.org/10.5281/zenodo.25554939) · [Zenodo record](https://zenodo.org/records/25710817)

**Keywords:** perpetual points, 6D hyperchaotic system, hidden attractors, sum of squares, interval arithmetic, saddle-node bifurcation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a recent study of a six-dimensional autonomous hyperchaotic system with hidden attractors derived from Sprott’s time-reversible flow (arXiv:2612.10619v1, Eq. (4) and Section 4.3), M. I. Kopp identified two families of perpetual points (J(x)F(x) = 0, F(x) ≠ 0)—the two-dimensional invariant plane Π = {x₂ = x₅ = x₆ = 0, x₁ + ax₄ = 0} and the on-axis pair P_± = (0, ±√(1-(1+a)/k), 0, 0, 0, 0)—and reported from a numerical search (4,000 random initial guesses) that no further perpetual points appear. We establish the global algebraic classification of perpetual points across all a > 0, k > 0, prove unconditional completeness down to a uniform coupling threshold (sharp as the large-k limit), and certify off-axis bifurcation below it. First, exact algebraic elimination partitions all perpetual points into three mutually exclusive classes and reduces off-axis solutions (x₂ ≠ 0, x₄ ≠ 0) to a single scalar equation R(z; a, k) = 0 in z = kx₃ ≠ 0, coupled to an implicit variable v = 1/(x₄² − 1) ∈ (0, a). Second, we prove unconditionally that for all a ≥ 1/4 and all k > 0, no off-axis perpetual points exist via the explicit rational sum-of-squares floor 416P₁(v, 1/4 + d) ≥ 17 > 0 (also formalized in pure-Init Lean 4), and we sharpen this to k-independent uniform thresholds a_(∞):= sup {a ∈ (0, 1/4]: inf_(v ∈ (0, a))M(v, a) < 0} and a_(+∞):= sup {a ∈ (0, 1/4]: inf_(v ∈ (0, a))M₊(v, a) < 0} satisfying lim_(k → ∞)a_(c)⁻(k) = a_(∞), lim_(k → ∞)a_(c)⁺(k) = a_(+∞), and the certified rational brackets 153/1000 < a_(+∞) < 77/500 < 4/25 < a_(∞) < 1/6 (a_(+∞) ≈ 0.153977, a_(∞) ≈ 0.165231), so global completeness holds unconditionally for all a ≥ a_(∞) (in particular all a ≥ 1/6) and all k > 0, with an asymptotic half-line asymmetry gap a_(∞) − a_(+∞) > 3/500. Third, we prove that for every 0 < a ≤ 1/2 and k > 0, where v is a single-valued function of z, R(z) diverges to +∞ as z → 0^(±) and linearly as |z| → ∞ (R(z) = (2a(a+2))/(k)|z| + O(1)), and satisfies the strict half-line asymmetry R(−|z|) < R(+|z|); moreover, for every k > 0 and fixed z ≠ 0 one has R(z; a, k) → −1 as a → 0⁺, yielding strict threshold ordering 0 < a_(c)⁺(k) < a_(c)⁻(k) and at least 8 off-axis perpetual points for all sufficiently small a > 0, while whenever R is negative somewhere on a half-line it has at least two roots there, and large-|z| outer-branch roots exponentially approach |x_4| ≈ √(1+1/a) and |x_1| ≈ a√(1+1/a). Finally, pure-rational Taylor-interval Intermediate Value Theorem certificates establish genuine six-dimensional off-axis perpetual points below the threshold: at least 8 distinct points at (k, a) = (20, 1/10) (including an outer pair matching √(11) to 8–11 digits), at least 8 at (k, a) = (5, 1/10), at least 4 on z < 0 at (k, a) = (20, 3/20), and at least 4 on z > 0 at both (k, a) = (20, 7/50) and (k, a) = (20, 1/7), yielding the rigorous brackets 3/20 < a_(c)⁻(20) ≤ a_(∞) < 1/6 and 1/7 < a_(c)⁺(20) ≤ a_(+∞) < 77/500. All claims concern perpetual points only; no new attractor is claimed. Keywords: perpetual points, 6D hyperchaotic system, hidden attractors, sum of squares, interval arithmetic, saddle-node bifurcation, B2AGI, Transoperability, Theory of Transoperability, ToT.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kopp6d-perpetual-points-reproduction-1.0.6.zip |  | `8e3ad04021565da9855744a5427250845e851f3f542388ddff95191f255676ea` | [Zenodo](https://zenodo.org/records/25710817/files/kopp6d-perpetual-points-reproduction-1.0.6.zip?download=1) |
| Jung_2026_kopp6d-perpetual-points.pdf |  | `42258059c77ac7c6ab45b914ee353153176f2532de517aab4efd48a619c687be` | [Zenodo](https://zenodo.org/records/25710817/files/Jung_2026_kopp6d-perpetual-points.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Kopp6DPerpetualPoints.lean`: `'Kopp6DPerpetualPoints.thm4_s_equivariance_exact' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_kopp6d_perpetual_points.py` (-ISB, -ISBO): `KOPP6D_VERIFIER_PASS struct=26 sos_grid=150 m_boxes=71 mpos_boxes=470 ivt_roots=(k20_a10:4->8pts,k5_a10:4->8pts,k20_a15:`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25710817](https://doi.org/10.5281/zenodo.25710817) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25704236](https://doi.org/10.5281/zenodo.25704236) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25695911](https://doi.org/10.5281/zenodo.25695911) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25690443](https://doi.org/10.5281/zenodo.25690443) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675239](https://doi.org/10.5281/zenodo.25675239) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652560](https://doi.org/10.5281/zenodo.25652560) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25554940](https://doi.org/10.5281/zenodo.25554940) |

## Cite

```bibtex
@misc{jung25554939,
  author = {Jung, Henry Chan},
  title = {Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness and Off-Axis Bifurcation},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25710817}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
