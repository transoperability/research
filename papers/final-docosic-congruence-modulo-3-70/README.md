# Final Docosic Congruence Modulo 3^(70) and Unit-Division 3-adic Block Lifting at B = 3^(15)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25742980](https://doi.org/10.5281/zenodo.25742980) · [All versions: 10.5281/zenodo.25540863](https://doi.org/10.5281/zenodo.25540863) · [Zenodo record](https://zenodo.org/records/25742980)

**Keywords:** 3-adic, Catalan, Hensel, docosic window, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We complete the docosic window (m = 22) of the 3-adic binomial-square-root expansion y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) at precision M_(Y) = 3⁷⁰ (reduced modulus M_(D) = 3⁶⁷, active 22nd Catalan term modulo 27). Because the preceding block size B = 3¹⁴ = 4782969 terminates at exactness ceiling v₃(BS₁ − B²e₂) = 69, we upgrade to B = 3¹⁵ = 14348907 and introduce a unit-division 3-adic polynomial shift-lifting recurrence F_(r + 1)(X) = F_(r)(X) (F_(r)(X + B_(r))/F_(r)(B_(r))) (F_(r)(X + 2B_(r))/F_(r)(2B_(r))), exact as an identity for the untruncated polynomials and certified at the truncation used here (r_(start) = 7, d = 12, L = 75) for P₀ and the coefficients of X⁰, …, X⁵ (with t ≥ 6 uncertified), that raises the ceiling by +5 to v₃(BS₁ − B²e₂) = 74. All 80 exact checks pass deterministically with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| final-docosic-congruence-modulo-3-70-reproduction-1.0.7.zip |  | `3b5704757e6265537029a1e62b8aa8c8ced76ab4ed4aa37ce45c4b439b68ee06` | [Zenodo](https://zenodo.org/records/25742980/files/final-docosic-congruence-modulo-3-70-reproduction-1.0.7.zip?download=1) |
| Jung_2026_final-docosic-congruence-modulo-3-70.pdf |  | `5707a52fc08c1e5c4e524c5010f92f75f610ae07fd0c31ce923325361620ee22` | [Zenodo](https://zenodo.org/records/25742980/files/Jung_2026_final-docosic-congruence-modulo-3-70.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod2503155504993241601315571986085849_docosic.py` (-ISB, -ISBO): `passed=80 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25742980](https://doi.org/10.5281/zenodo.25742980) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25733521](https://doi.org/10.5281/zenodo.25733521) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25725055](https://doi.org/10.5281/zenodo.25725055) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25695604](https://doi.org/10.5281/zenodo.25695604) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25683436](https://doi.org/10.5281/zenodo.25683436) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672193](https://doi.org/10.5281/zenodo.25672193) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619193](https://doi.org/10.5281/zenodo.25619193) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25540864](https://doi.org/10.5281/zenodo.25540864) |

## Cite

```bibtex
@misc{jung25540863,
  author = {Jung, Henry Chan},
  title = {Final Docosic Congruence Modulo 3^(70) and Unit-Division 3-adic Block Lifting at B = 3^(15)},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25742980}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
