# A sharp 6/5 lower bound for the 1:1 rhythm-ratio bin quotient

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25233129](https://doi.org/10.5281/zenodo.25233129) · [All versions: 10.5281/zenodo.24704842](https://doi.org/10.5281/zenodo.24704842) · [Zenodo record](https://zenodo.org/records/25233129)

**Keywords:** rhythm ratios, isochrony, bounded uniform intervals, Poisson null, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under a bounded uniform model of durations, the central rhythm-ratio bin has a width-normalized probability more than six fifths that of its flanks. An exact transfer recurrence gives rejection probabilities for overlapping pairs. At the five percent level, power drops from three to five durations and rises again at six.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rhythm-integer-null-reproduction-1.0.3.zip | 194,812 | `e3bdb526a4e660732933e31ef61ecefa38bd7d43afd6d111ab78d16c0127eda6` | [Zenodo](https://zenodo.org/records/25233129/files/rhythm-integer-null-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_rhythm-integer-null.pdf](Jung_2026_rhythm-integer-null.pdf) | 167,404 | `e2db620b0b07478a0ec33c7a838c1293a63095ef1796d959d95e941aae97ed2f` | [Zenodo](https://zenodo.org/records/25233129/files/Jung_2026_rhythm-integer-null.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `RhythmRatioNull.lean`: `'RhythmRatioNull.simplex_asymptotic_factor_strictly_increasing' depends on axioms: [propext, Quot.sound]`
- `verify_musica_rhythm_v1.py` (-ISB, -ISBO): `VERIFIED_OK grid=10 refexp=5 gamma=5 simplex=4 mc3=27.15`
- `verify_overlapping_pairs_exact.py` (-ISB, -ISBO): `OVERLAPPING_PAIRS_PASS L2:crit=None,pow=0 L3:crit=8,pow=33/50 L4:crit=8,pow=163/300 L5:crit=12,pow=839/1875 L6:crit=11,p`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25233129](https://doi.org/10.5281/zenodo.25233129) |

## Cite

```bibtex
@misc{jung24704842,
  author = {Jung, Henry Chan},
  title = {A sharp 6/5 lower bound for the 1:1 rhythm-ratio bin quotient},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25233129}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
