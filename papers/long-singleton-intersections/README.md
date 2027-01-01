# Long singleton intersections of binary partially ordered languages

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25225307](https://doi.org/10.5281/zenodo.25225307) · [All versions: 10.5281/zenodo.24749558](https://doi.org/10.5281/zenodo.24749558) · [Zenodo record](https://zenodo.org/records/25225307)

**Keywords:** partially ordered automata, finite language intersections, uniform language generation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Six infinite binary languages recognized by four-state partially ordered automata have exactly one word in common, bbaababaa. Its length is nine, while a finite intersection of two such languages permits at most six letters. For every state bound s of at least five, a fixed family of five factors isolates a word of length 4s minus 6. This revision distinguishes substring occurrences from accepting runs, explains the forced transitions, and compares the singleton construction with a growing family whose finite intersection contains many words.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| long-singleton-intersections-reproduction-1.0.3.zip | 142,625 | `c5177cd1346f73aa455ef6b7f7817704c5b2b709d7473d877bed5b6fac285b0d` | [Zenodo](https://zenodo.org/records/25225307/files/long-singleton-intersections-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_long-singleton-intersections.pdf](Jung_2026_long-singleton-intersections.pdf) | 122,933 | `a3c4cfa01f67081da8eaa1bbfb233c6e8421b4ae75b46abf495ac182b642461b` | [Zenodo](https://zenodo.org/records/25225307/files/Jung_2026_long-singleton-intersections.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_s4_forced_transitions.py` (-ISB, -ISBO): `S4_FORCED_TRANSITIONS_PASS checks=7 fails=0 k2_max_len=6_cnt=69 k6_word=bbaababaa_len=9_advances=18 baa_occs=2_l2_acc_ru`
- `verify_po_k_indep_20261202.py` (-ISB, -ISBO): `PO_INTERSECTION_PASS checks=16 fails=0 s2_monos=51_max=4 s3_monos=285_univ=19 s4_k6_len=9_dfa=17_len10surv=0 sep_s5_12=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25225307](https://doi.org/10.5281/zenodo.25225307) |

## Cite

```bibtex
@misc{jung24749558,
  author = {Jung, Henry Chan},
  title = {Long singleton intersections of binary partially ordered languages},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25225307}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
