# Universal Rectangle Similarity, Hyperbolic Homothety Loci, and Anisotropic Orthotope Pedal Duals

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25315749](https://doi.org/10.5281/zenodo.25315749) · [All versions: 10.5281/zenodo.25315748](https://doi.org/10.5281/zenodo.25315748) · [Zenodo record](https://zenodo.org/records/25315749)

**Keywords:** rectangle pedal iterate, hyperbolic homothety locus, orthotope pedal dual, anisotropic similarity, four-step pedal return $D^4P$, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Without a general similarity law, the second pedal iterate D_(P)²(R(2, 1)) of an off-center point P = (1/2, 1/3) in the rectangle R(2, 1) = [−2, 2] × [−1, 1] has four distinct squared edge lengths {202500/69649, 65536/41905, 26244/14065, 4096/23377}, indistinguishable at a glance from an irregular quadrilateral whose iterated pedals drift further from symmetry. Prior follow-ups (H1–H4) to the origin-centered baseline (Concept DOI 10.5281/zenodo.24749587; v1.0.1 10.5281/zenodo.24981499) kept the ambient polytope strictly equal-sided as the unit hypercube C_(d) = [−1, 1]^(d). Here we relax equal half-widths to arbitrary anisotropic orthotopes R(a)=_i=1^d[-a_i,a_i] (a_(i) > 0). First, in d = 2, we prove that for every rectangle R(a, b) and every interior point P = (x, y) ∈ (−a, a) × (−b, b) (z = x + iy), the fourth pedal iterate D_(P)⁴(R(a, b)) is an exact rectangle similar to R(a, b) via the complex vertex law D_P^4(R(a,b))-P = (a^2-x^2)(b^2-y^2)Q_a,b(z)(R(a,b)+P), where Q_(a, b)(z) = z⁴ − 2(a² − b²)z² + (a² + b²)² vanishes at the four rectangle vertices ±a ± ib. Consequently, D_(P)⁴(R(a, b)) is axis-aligned if and only if P lies on a coordinate axis or the focal rectangular hyperbola x² − y² = a² − b², which degenerates to the D₄ diagonals x = ±y precisely when a = b. Second, in arbitrary dimension d ≥ 2, we prove that D₀²(R(a)) is similar to R(a) if and only if the sorted half-widths are log-palindromic (a_(i)a_(d + 1 − i) = a₁a_(d), automatic in d = 2 and generically false for d ≥ 3), whereas D_0^4(R(a))=1S(a)T(a)R(a) is always homothetic; under single-axis shifts P = (t, 0, …, 0), D_(P)²(R(a)) − P is an anisotropic (d − 1)-orthotopic frustum and D_(P)⁴ splits opposite edges for d ≥ 3 and t ≠ 0. All claims are verified in exact rational arithmetic across 37 two-dimensional cases, 7 higher-dimensional centered orthotopes (d = 2, …, 5), and 4 three-dimensional off-center cases.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-rectangle-similarity-hyperbolic-homothety-loci-reproduction-1.0.0.zip | 102,946 | `88e13aa48d1b68a0b5dc0fd47bb22bb39a6e7e6df780fd652fdabc28f34be2cb` | [Zenodo](https://zenodo.org/records/25315749/files/universal-rectangle-similarity-hyperbolic-homothety-loci-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-rectangle-similarity-hyperbolic-homothety-loci.pdf](Jung_2026_universal-rectangle-similarity-hyperbolic-homothety-loci.pdf) | 92,255 | `13c72b32037533e6d8ad291e7d8c18db48a6624c765fe067ed4e5b1c38db2b91` | [Zenodo](https://zenodo.org/records/25315749/files/Jung_2026_universal-rectangle-similarity-hyperbolic-homothety-loci.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ORTHOTOPE_PEDAL_PASS c2_rect=37/37 orth_d=7/7 d3_off=4/4 pos_ctrl=True neg_ctrl=True sharpness=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25315749](https://doi.org/10.5281/zenodo.25315749) |

## Cite

```bibtex
@misc{jung25315748,
  author = {Jung, Henry Chan},
  title = {Universal Rectangle Similarity, Hyperbolic Homothety Loci, and Anisotropic Orthotope Pedal Duals},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25315749}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
