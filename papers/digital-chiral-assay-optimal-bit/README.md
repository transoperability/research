# Optimal Achiral Side-Information Bits in an Ideal Digital Chiral Assay: Zero-Excess Global Optima and Dilute Nonzero-Excess Switching

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25226437](https://doi.org/10.5281/zenodo.25226437) · [All versions: 10.5281/zenodo.25226436](https://doi.org/10.5281/zenodo.25226436) · [Zenodo record](https://zenodo.org/records/25226437)

**Keywords:** digital chiral assay, enantiomeric excess, Fisher information, Poisson-Skellam model, optimal quantization, binary symmetric channel, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Which single bit of the total molecule count is most informative when a chiral detector records only a thresholded sign? In an ideal Poisson model at zero enantiomeric excess, with detection thresholds of at least two, the best bit separates counts 2, 4 and 6 from the other informative counts. Rational certificates locate the optimum for each of five readout classes. At fixed nonzero excess, the dilute limit identifies separate switches caused by bit errors and by the size of the excess. These are model predictions, not experimental measurements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_digital-chiral-assay-optimal-bit.pdf](Jung_2026_digital-chiral-assay-optimal-bit.pdf) | 179,927 | `45dc71872ace6be1213b925166931a1969c5763b8d4bdebc07565209a8ba13b3` | [Zenodo](https://zenodo.org/records/25226437/files/Jung_2026_digital-chiral-assay-optimal-bit.pdf?download=1) |
| digital-chiral-assay-optimal-bit-reproduction-1.0.0.zip | 201,143 | `9d38dbdf048f76734c6ef100ce18ca98dd2323cad17cb29a5f14c524f002f2f1` | [Zenodo](https://zenodo.org/records/25226437/files/digital-chiral-assay-optimal-bit-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `tail.py` (-ISB, -ISBO): `effective fixed-count tail tests 301950`
- `checks.py` (-ISB, -ISBO): `a 50 critical excess times 1e7 bracket 7149054 7149055`
- `unique.py` (-ISB, -ISBO): `full loading x1e12 5180199812074 5180199812274 eff x1e13 8398580114204 8398580114205 log curvature upper x1e3 -147`
- `finite.py` (-ISB, -ISBO): `full upper and localization pass`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-15 | [10.5281/zenodo.25226437](https://doi.org/10.5281/zenodo.25226437) |

## Cite

```bibtex
@misc{jung25226436,
  author = {Jung, Henry Chan},
  title = {Optimal Achiral Side-Information Bits in an Ideal Digital Chiral Assay: Zero-Excess Global Optima and Dilute Nonzero-Excess Switching},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25226437}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
