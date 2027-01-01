# An upper bound of 319 for binary single-deletion-correcting codes of length 12

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-08 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.24974418](https://doi.org/10.5281/zenodo.24974418) · [All versions: 10.5281/zenodo.24706099](https://doi.org/10.5281/zenodo.24706099) · [Zenodo record](https://zenodo.org/records/24974418) · [한국어](README_KO.md)

**Keywords:** deletion-correcting codes, Varshamov–Tenengolts codes, weight profiles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We prove A_2(12,1)≤319 for binary codes correcting one deletion, improving the upper bound 320 of No. We reduce a hypothetical 320-word code to a code containing both constant words. Exact certificates exclude twelve orbits under reversal and complementation and reduce the weight counts to one remaining profile. A split by deletion fees then excludes that profile. The accompanying Python verifier replays the case reductions and their integer certificates without an optimization solver. A separate exact-rational implementation checks the bounds in all 79 outer-module leaf certificates. Lean 4 checks the arithmetic cover of 33,856 ordered profiles under the weight caps. The zero-syndrome Varshamov–Tenengolts code has 316 words at length 12. The existence of a 317-word code remains open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.
Open question. The zero-syndrome Varshamov–Tenengolts code has 316 words at length 12; this note rules out 320 words, so $A_2(12,1)\le 319$, and the existence of a 317-word code — the case that would decide Sloane's Conjecture 2.6 at length 12 — remains open. First challenge: length 12: a 317-word single-deletion-correcting binary code, or a 317-word exclusion Start from: verification/verify_vt0_lower.py, certificates/check_sdc12_fee_cover.py, verification/VT319OuterCover.lean

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_informatica-sdc12-upper-319.pdf](Jung_2026_informatica-sdc12-upper-319.pdf) | 116,572 | `md5:381fa9b5f5169b33151cc242236aa489` | [Zenodo](https://zenodo.org/records/24974418/files/Jung_2026_informatica-sdc12-upper-319.pdf?download=1) |
| informatica-sdc12-upper-319-1.0.5.zip | 27,209,067 | `md5:20d1ecb8c0638bdb7f676d5711203a51` | [Zenodo](https://zenodo.org/records/24974418/files/informatica-sdc12-upper-319-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-08 | [10.5281/zenodo.24974418](https://doi.org/10.5281/zenodo.24974418) |
| 1.0.4 | 2026-12-08 | [10.5281/zenodo.24945429](https://doi.org/10.5281/zenodo.24945429) |
| 1.0.3 | 2026-12-04 | [10.5281/zenodo.24792559](https://doi.org/10.5281/zenodo.24792559) |
| 1.0.2 | 2026-12-03 | [10.5281/zenodo.24762259](https://doi.org/10.5281/zenodo.24762259) |
| 1.0.1 | 2026-12-01 | [10.5281/zenodo.24706100](https://doi.org/10.5281/zenodo.24706100) |

## Cite

```bibtex
@misc{jung24706099,
  author = {Jung, Henry Chan},
  title = {An upper bound of 319 for binary single-deletion-correcting codes of length 12},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24974418}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
