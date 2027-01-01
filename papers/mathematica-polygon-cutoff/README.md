# Exact completion in odd regular polygons reduces to sum covers from defect 79

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-16 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25278641](https://doi.org/10.5281/zenodo.25278641) · [All versions: 10.5281/zenodo.24735513](https://doi.org/10.5281/zenodo.24735513) · [Zenodo record](https://zenodo.org/records/25278641) · [한국어](README_KO.md)

**Keywords:** odd regular polygons, reflection defect, cyclic sum covers, additive bases, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For failures of exact completion in odd regular polygons, Jeonghwan Lee's Theorem S8.2 establishes the identity F(t)=(t+2)-(t+2) across the uniform tail t ≥ 156, where F(t) is the greatest size of a set failing exact completion at reflection defect t and (u) is the greatest odd cyclic order admitting a sum cover of size u. We separate three regimes: (i) Lee's baseline uniform threshold t ≥ 156; (ii) our uniform extension to every integer t ≥ 79, proved via four families of coprime three-fibre covers that reduce Lee's maximum padding from 17 elements to 7; and (iii) 26 individually certified defects below 79. The 26 finite certificates do not cover the entire interval below 79: 18 defects in [35, 78] (starting at t = 78, where the quadratic threshold inequality D(M, t + 2) > 0 flips negative for all covers fitting the t + 2 hole budget) and all t ≤ 34 remain unresolved by this reduction. The Lean 4 kernel checks the uniform arithmetic, and pure-integer Python verifiers check the finite witnesses and the 78-versus-79 boundary. For strict sum covers, Lean checks a six-element cover modulo 13, and DRAT refutations accompany the known exclusions of seven elements modulo 19 and eight modulo 23.
Open question. The reduction determines F(t) only at certified defects, leaving 18 defects in [35, 78] and all t ≤ 34 unresolved, and whether an odd-order strict sum cover can give a coefficient above 53/144 is open. First challenge: t = 1, since all t ≤ 34 remain unresolved Start from: verification/verify_polygon_cutoff.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_mathematica-polygon-cutoff.pdf](Jung_2026_mathematica-polygon-cutoff.pdf) | 135,128 | `md5:f93a100d790d52ea48336a2ebfebaa3c` | [Zenodo](https://zenodo.org/records/25278641/files/Jung_2026_mathematica-polygon-cutoff.pdf?download=1) |
| mathematica-polygon-cutoff-reproduction-1.0.3.zip | 370,827 | `md5:477ad938fa8b3392d4107a5ebf30dfac` | [Zenodo](https://zenodo.org/records/25278641/files/mathematica-polygon-cutoff-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25278641](https://doi.org/10.5281/zenodo.25278641) |
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25243380](https://doi.org/10.5281/zenodo.25243380) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24983144](https://doi.org/10.5281/zenodo.24983144) |
| 1.0.0 | 2026-12-02 | [10.5281/zenodo.24735514](https://doi.org/10.5281/zenodo.24735514) |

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

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
