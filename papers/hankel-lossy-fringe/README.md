# Exact Hankel-rank dichotomy for full-contrast lossy interferometric fringe narrowing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25858186](https://doi.org/10.5281/zenodo.25858186) · [All versions: 10.5281/zenodo.25857051](https://doi.org/10.5281/zenodo.25857051) · [Zenodo record](https://zenodo.org/records/25858186)

**Keywords:** interferometry, photon loss, Hankel matrix, fringe narrowing, photon-number-resolving detection, B2AGI, Transoperability, Theory of Transoperability, ToT, \\

## Abstract

Let |ψ=∑_m=0^N c_m |m,N-m be a pure two-mode N-photon probe passing through equal arm transmission η ∈ (0, 1) prior to phase-sensitive photon-number-resolving detection. We prove that in every k-photon output sector (0 ≤ k ≤ N, L = N − k), the (k + 1) × (L + 1) Kraus matrix M_(k) factors identically as M_(k) = η^(k/2)(1 − η)^(L/2)D_(row)^((k))H_(k, L)(c̃)D_(col)^((L)), where D_(row)^((k)) and D_(col)^((L)) are strictly positive diagonal matrices and H_(k, L)(c̃) is the Hankel matrix of factorial-rescaled amplitudes c_m=c_m√(m!(N-m)!). Consequently, the post-loss state preserves full-contrast rank-one structure across sectors precisely when rank H_(k, L)(c̃) = 1. We further establish universal binomial half-loss floors (F_(Bin)(2m, 1/2) > 1/2 for m ≥ 1 and F_(Bin)(2m + 1, 1/2) = 1/2 for m ≥ 0), a universal sub-half no-super-SQL bound r + 1 ≤ 2^(r) (strict for r ≥ 2), a universal > 1/3 loss-cap attainment bound (k + 1)^(k) < 3k^(k), and a sharp separation between local null-resolution curvature and global FWHM governed by the certified threshold η_(c)(1) = 1/(2 − ln 2) ∈ (0.7651, 0.7653). Every combinatorial identity, rational threshold, polynomial inequality, and finite-N benchmark is verified by a pure-integer Python script with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| hankel-lossy-fringe-reproduction-1.0.1.zip | 98,270 | `395b627e8eb5b81279e796b5a07f05ffa9435071df2c594a0a1820b4a175ec19` | [Zenodo](https://zenodo.org/records/25858186/files/hankel-lossy-fringe-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_hankel-lossy-fringe.pdf](Jung_2026_hankel-lossy-fringe.pdf) | 91,539 | `09814846850dc7118f64f4b68da1e960d05fb8d4bc0d894d4eeac43f2f48996a` | [Zenodo](https://zenodo.org/records/25858186/files/Jung_2026_hankel-lossy-fringe.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_lossy_fringe.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lossy_fringe.py` (-ISB, -ISBO): `PASS_ALL WILDFEUER 2612.49108`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858186](https://doi.org/10.5281/zenodo.25858186) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25857052](https://doi.org/10.5281/zenodo.25857052) |

## Cite

```bibtex
@misc{jung25857051,
  author = {Jung, Henry Chan},
  title = {Exact Hankel-rank dichotomy for full-contrast lossy interferometric fringe narrowing},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858186}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
