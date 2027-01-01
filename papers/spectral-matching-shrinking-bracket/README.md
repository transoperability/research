# Sign certificates for a bracket of width 1/(24β) around the crossing parameter of Ma, Shan and Chen

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25228016](https://doi.org/10.5281/zenodo.25228016) · [All versions: 10.5281/zenodo.24993519](https://doi.org/10.5281/zenodo.24993519) · [Zenodo record](https://zenodo.org/records/25228016)

**Keywords:** spectral radius, matching number, extremal graph, quadratic field, polynomial positivity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ma, Shan and Chen determine a spectral threshold by the crossing of two polynomial roots. We bound the crossing parameter in an interval of width 1/(24β). Rounding the endpoints gives the same threshold for a set of matching numbers of natural density one. A Pell orbit gives infinitely many exceptions to endpoint agreement, and rational bisection resolves one such case.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| spectral-matching-shrinking-bracket-reproduction-1.0.1.zip | 119,494 | `3b9066cb952b7dca4adaf962dd38ce6b2474e4117b35be208477a75ea53c8d43` | [Zenodo](https://zenodo.org/records/25228016/files/spectral-matching-shrinking-bracket-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_spectral-matching-shrinking-bracket.pdf](Jung_2026_spectral-matching-shrinking-bracket.pdf) | 106,493 | `ddb77b619b2fc302510a981ca704b3312ead81f7f359e35004123d48483af2f1` | [Zenodo](https://zenodo.org/records/25228016/files/Jung_2026_spectral-matching-shrinking-bracket.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pell_orbit_counterexample.py` (-ISB, -ISBO): `PELL_ORBIT_COUNTEREXAMPLE_PASS beta=23477603875063170985 n=15369699556237933302 norm=973980 period=686 bisections=201 m_`
- `verify_spectral_matching_density1.py` (-ISB, -ISBO): `SPECTRAL_MATCHING_DENSITY1_PASS univ_4signs=4/4 exact_5_100=96/96(old_92/96_closed:M12=351,M41=4168,M67=11167,M96=22959)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-15 | [10.5281/zenodo.25228016](https://doi.org/10.5281/zenodo.25228016) |

## Cite

```bibtex
@misc{jung24993519,
  author = {Jung, Henry Chan},
  title = {Sign certificates for a bracket of width 1/(24β) around the crossing parameter of Ma, Shan and Chen},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25228016}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
