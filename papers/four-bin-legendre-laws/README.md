# Four-bin Legendre laws with prescribed uniform moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-14 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25174309](https://doi.org/10.5281/zenodo.25174309) · [All versions: 10.5281/zenodo.24982517](https://doi.org/10.5281/zenodo.24982517) · [Zenodo record](https://zenodo.org/records/25174309) · [한국어](README_KO.md)

**Keywords:** convex regression, moment constraints, Legendre polynomials, adaptive sampling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How much does knowing a finite list of moments help when estimating a convex stop-loss transform from noisy queries? On four bins, signed Legendre perturbations produce sixteen laws per degree while preserving every lower moment. A sign flip of degree two on a bin of width h separates the responses by h³/30 in integrated absolute error. For an interior moment vector, an adaptive Gaussian experiment admits a minimax lower bound with exponent 2/5 at fixed noise. We also give a two-point lower bound for fixed designs. The exact rational program checks the moment identities and selected scale calculations. The statistical lower bounds are proved in the paper.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| four-bin-legendre-laws-reproduction-1.0.1.zip | 137,165 | `b2fe0c43bcee954ae4a4cf5d1cf0ab78752cdff8cc2860198c15be886e59b52c` | [Zenodo](https://zenodo.org/records/25174309/files/four-bin-legendre-laws-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_four-bin-legendre-laws.pdf](Jung_2026_four-bin-legendre-laws.pdf) | 128,558 | `f51d0578e07719ae41d76ba567dbcbf6772830d44d91d5aafedeebf0e045eaa2` | [Zenodo](https://zenodo.org/records/25174309/files/Jung_2026_four-bin-legendre-laws.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_legendre.py` (-ISB, -ISBO): `LEGENDRE_MOMENTS_PASS exact_scales=4 moments=96 unit_moments_d2_to_20=19/19 multibin_cancellation=16/16 integral_p2=1/30`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-14 | [10.5281/zenodo.25174309](https://doi.org/10.5281/zenodo.25174309) |

## Cite

```bibtex
@misc{jung24982517,
  author = {Jung, Henry Chan},
  title = {Four-bin Legendre laws with prescribed uniform moments},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25174309}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
