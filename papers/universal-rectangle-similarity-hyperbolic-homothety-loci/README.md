# Complex Multipliers and Frustum Splitting for Orthotope Pedal Iterates

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25703028](https://doi.org/10.5281/zenodo.25703028) · [All versions: 10.5281/zenodo.25315748](https://doi.org/10.5281/zenodo.25315748) · [Zenodo record](https://zenodo.org/records/25703028)

**Keywords:** pedal polytope, anisotropic orthotope, rectangle similarity, focal hyperbola, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Without a closed similarity formula, the second pedal iterate D_(P)²(R(2, 1)) of an off-center point P = (1/2, 1/3) in the rectangle R(2, 1) = [−2, 2] × [−1, 1] has four distinct squared edge lengths {202500/69649, 65536/41905, 26244/14065, 4096/23377}, indistinguishable at a glance from an irregular quadrilateral whose iterated pedals drift further from symmetry. Prior follow-ups (H1–H4) to the origin-centered baseline (Concept DOI 10.5281/zenodo.24749587; v1.0.1 10.5281/zenodo.24981499) kept the ambient polytope equal-sided as the unit hypercube C_(d) = [−1, 1]^(d). Here we relax equal half-widths to arbitrary anisotropic orthotopes R(a)=_i=1^d[-a_i,a_i] (a_(i) > 0). First, in d = 2, the classical n-gon pedal return theorem (Boutin; Thébault 1941; Stewart 1940; Zwierzyński 2026) already guarantees that D_(P)⁴(R(a, b)) is similar to R(a, b); we make this explicit for every rectangle R(a, b) and every interior point P = (x, y) ∈ (−a, a) × (−b, b) (z = x + iy) via the complex homothety-rotation law D_(P)⁴(R(a, b)) − P = Λ (R(a, b) − P) with = -(a^2-x^2)(b^2-y^2)Q_a,b(z) and Q_(a, b)(z) = z⁴ − 2(a² − b²)z² + (a² + b²)². Because Re Q_(a, b)(z) > 0 throughout the interior, tan θ is always finite and D_(P)⁴(R(a, b)) is axis-aligned if and only if P lies on a coordinate axis or the focal rectangular hyperbola x² − y² = a² − b², degenerating to x = ±y precisely when a = b. Second, in arbitrary dimension d ≥ 2, building on the centered-box duality formulas D₀²(R(a)) and D₀⁴(R(a)) of Zwierzyński (Proposition 4.2), we prove that D₀²(R(a)) is similar to R(a) if and only if the sorted half-widths are log-palindromic (a_((i))a_((d + 1 − i)) = a₍₁₎a_((d))); under single-axis shifts P = (t, 0, …, 0), D_(P)²(R(a)) − P is an anisotropic (d − 1)-orthotopic frustum (prismatoid), and for d ≥ 3 and t ≠ 0 at least one pair of opposite side half-widths of D_(P)⁴ differs (with exact coincidence root t^*=(√(248985)-445)/104≈ 0.720470 for the x₂ pair of R(1, 2, 3)). Exact rational checks cover 37 two-dimensional cases (including step-4 vertex correspondence), 7 centered-orthotope formula checks (d = 2, …, 5), 4 three-dimensional off-center cases, and higher-dimensional frustum-splitting checks (d = 3, 4, 5).

Open question. If each pedal step is read as a labelled polygon (feet on the lines through consecutive vertices), the classical theorem [cited in the paper] guarantees that D_(P)⁴ of a parallelogram is similar to it whenever the steps are nondegenerate. With the convex-hull definition used here, convexity can fail (e.g., for vertices (0, 0), (4, 0), (7, 1), (3, 1) and P = (3, 1/5), the hull vertex counts are 4, 3, 3, 3). For which interior points P of a parallelogram are the first three pedal quadrilaterals …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-rectangle-similarity-hyperbolic-homothety-loci-reproduction-1.0.4.zip |  | `6c7546b922d55c2b6322bc6f17fb3da8402990636adfea7905126b0e63e32516` | [Zenodo](https://zenodo.org/records/25703028/files/universal-rectangle-similarity-hyperbolic-homothety-loci-reproduction-1.0.4.zip?download=1) |
| Jung_2026_universal-rectangle-similarity-hyperbolic-homothety-loci.pdf |  | `6d6a51fc4d0dc8ac8a27d32539e8f48312db094efdcb707cf269f6df7cf6b974` | [Zenodo](https://zenodo.org/records/25703028/files/Jung_2026_universal-rectangle-similarity-hyperbolic-homothety-loci.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ORTHOTOPE_PEDAL_PASS c2_rect=37/37 orth_d=7/7 d3_off=4/4 frustum_nd=6/6 r123_flip=True pos_ctrl=True neg_ctrl=True sharp`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25703028](https://doi.org/10.5281/zenodo.25703028) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25678926](https://doi.org/10.5281/zenodo.25678926) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673051](https://doi.org/10.5281/zenodo.25673051) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654124](https://doi.org/10.5281/zenodo.25654124) |

## Cite

```bibtex
@misc{jung25315748,
  author = {Jung, Henry Chan},
  title = {Complex Multipliers and Frustum Splitting for Orthotope Pedal Iterates},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25703028}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
