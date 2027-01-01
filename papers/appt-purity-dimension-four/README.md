# The purity threshold for absolutely PPT spectra in local dimension four is 14

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25233763](https://doi.org/10.5281/zenodo.25233763) · [All versions: 10.5281/zenodo.24779902](https://doi.org/10.5281/zenodo.24779902) · [Zenodo record](https://zenodo.org/records/25233763)

**Keywords:** absolute positive partial transpose, spectral purity, quantum states, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For absolutely PPT spectra in dimension four by n, the unique purity maximizer switches from the one-spike spectrum to the central spectrum at n = 14. Exact vertex enumeration covers n from 4 through 24. Three spectral inequalities give the general sufficient bound n ≥ (m + 1)² for m ≥ 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_appt-purity-dimension-four.pdf](Jung_2026_appt-purity-dimension-four.pdf) | 143,081 | `30f035457b6e77abb5402d58b055f82081b08cc90453a81b4dba4fcf1b7f8fc4` | [Zenodo](https://zenodo.org/records/25233763/files/Jung_2026_appt-purity-dimension-four.pdf?download=1) |
| appt-purity-dimension-four-reproduction-1.0.3.zip | 166,812 | `9e2e5e8ea0ce2199a04485cfd37aa15c6ffd574c43178cde5a7b20d14fe2d99e` | [Zenodo](https://zenodo.org/records/25233763/files/appt-purity-dimension-four-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ApptM4ExactTheory.lean`: `'ApptM4ExactTheory.odd_parity_residual_identity' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_appt_m4_exact.py` (-ISB, -ISBO): `APPT_M4_EXACT_AND_THRESHOLD_VERIFIED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25233763](https://doi.org/10.5281/zenodo.25233763) |

## Cite

```bibtex
@misc{jung24779902,
  author = {Jung, Henry Chan},
  title = {The purity threshold for absolutely PPT spectra in local dimension four is 14},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25233763}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
