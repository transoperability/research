# Exact completion in odd regular polygons reduces to sum covers from defect 79

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-16 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25278641](https://doi.org/10.5281/zenodo.25278641) · [All versions: 10.5281/zenodo.24735513](https://doi.org/10.5281/zenodo.24735513) · [Zenodo record](https://zenodo.org/records/25278641) · [한국어](README_KO.md)

**Keywords:** odd regular polygons, reflection defect, cyclic sum covers, additive bases, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For failures of exact completion in odd regular polygons, Jeonghwan Lee’s Theorem S8.2 establishes the identity F(t)=(t+2)-(t+2) across the uniform tail t ≥ 156, where F(t) is the greatest size of a set failing exact completion at reflection defect t and (u) is the greatest odd cyclic order admitting a sum cover of size u. We separate three regimes: (i) Lee’s baseline uniform threshold t ≥ 156; (ii) our uniform extension to every integer t ≥ 79, proved via four families of coprime three-fibre covers that reduce Lee’s maximum padding from 17 elements to 7; and (iii) 26 individually certified defects below 79. The 26 finite certificates do not cover the entire interval below 79: 18 defects in [35, 78] (starting at t = 78, where the quadratic threshold inequality D(M, t + 2) > 0 flips negative for all covers fitting the t + 2 hole budget) and all t ≤ 34 remain unresolved by this reduction. The Lean 4 kernel checks the uniform arithmetic, and pure-integer Python verifiers check the finite witnesses and the 78-versus-79 boundary. For strict sum covers, Lean checks a six-element cover modulo 13, and DRAT refutations accompany the known exclusions of seven elements modulo 19 and eight modulo 23.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_mathematica-polygon-cutoff.pdf](Jung_2026_mathematica-polygon-cutoff.pdf) | 135,128 | `24b82e7c0eb5f60159e835165c025bf2bae05fe534eed1d7678bc530614daee5` | [Zenodo](https://zenodo.org/records/25278641/files/Jung_2026_mathematica-polygon-cutoff.pdf?download=1) |
| mathematica-polygon-cutoff-reproduction-1.0.3.zip | 370,827 | `e0d7f601af736730522758c3481f46d5e060d88f2782a83cfe8ac10e13a8bbed` | [Zenodo](https://zenodo.org/records/25278641/files/mathematica-polygon-cutoff-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PolygonCutoffBounds.lean`: `'witness_w13_k6_strict' does not depend on any axioms`
- `check_strict_cover_encoding.py` (-ISB, -ISBO): `STRICT_COVER_CNF_MATCH order=23 size=8 vars=516 clauses=1393`
- `verify_boundary_78_79.py` (-ISB, -ISBO): `BOUNDARY_78_79_PASS max3_u80=1725 D3_78=-62 max2_u80=1599 D2_78=-566 D3_77=104 D3_79=874 positive=2/2 sharpness=2/2 nega`
- `verify_polygon_cutoff.py` (-ISB, -ISBO): `VERIFIED_OK ge79=77 sub79=26 positive_checks=2/2 strict13_6=True drat_certs=2/2 boundary_checks=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25278641](https://doi.org/10.5281/zenodo.25278641) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25243380](https://doi.org/10.5281/zenodo.25243380) |

## Cite

```bibtex
@misc{jung24735513,
  author = {Jung, Henry Chan},
  title = {Exact completion in odd regular polygons reduces to sum covers from defect 79},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25278641}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
