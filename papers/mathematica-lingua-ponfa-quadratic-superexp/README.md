# For every s>=3, s+1 binary partially ordered automata with s states meet in a finite language of s^Theta(s) words

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-14 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25171437](https://doi.org/10.5281/zenodo.25171437) · [All versions: 10.5281/zenodo.25022757](https://doi.org/10.5281/zenodo.25022757) · [Zenodo record](https://zenodo.org/records/25171437)

**Keywords:** partially ordered automata, nondeterministic finite automata, intersection of regular languages, finite languages, language generation in the limit, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How many words can survive when several infinite languages have a finite intersection? For each integer s ≥ 3 we give s + 1 binary partially ordered nondeterministic automata with s states each. One automaton fixes the number of separators. Each remaining automaton bounds a single block, so the number of common words is a product of independent block counts. The intersection contains s^Θ(s) words, with longest word of length floor((3s² − 2s − 4)/4). For s = 7 this gives 43,200 words of maximum length 32. We compare the construction with the product-depth bound in Butoi and Cotterell and provide two exact Python checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-lingua-ponfa-quadratic-superexp-reproduction-1.0.3.zip | 138,357 | `77d77e104cac41e4dc230734c4c51520e9cb2b9d05a65cea77b1ffaff444fde6` | [Zenodo](https://zenodo.org/records/25171437/files/mathematica-lingua-ponfa-quadratic-superexp-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf](Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf) | 118,428 | `9e51ba5b51c473a2f8090e250ec67c2d7b3174763258ec0f25cad3831fa3d4ff` | [Zenodo](https://zenodo.org/records/25171437/files/Jung_2026_mathematica-lingua-ponfa-quadratic-superexp.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ponfa_quadratic.py` (-ISB, -ISBO): `PONFA_QUADRATIC_PASS product_s3to7=5/5 s5_card=288>251 s7_card=43200>3431 s7_len=32 beats_bc_s5to30=26/26 negative_contr`
- `verify_ponfa_upper_bound.py` (-ISB, -ISBO): `PONFA_UPPER_PASS witness_s3to7=5/5 two_factor_L2_s1to7=7/7 ratio_strict_below_3_4_s3to500=498/498 card_ub_s3to30=28/28 b`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-14 | [10.5281/zenodo.25171437](https://doi.org/10.5281/zenodo.25171437) |

## Cite

```bibtex
@misc{jung25022757,
  author = {Jung, Henry Chan},
  title = {For every s>=3, s+1 binary partially ordered automata with s states meet in a finite language of s^Theta(s) words},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25171437}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
