# Signless Laplacian cospectrality and character collisions in (C44) fullerene duals

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25613877](https://doi.org/10.5281/zenodo.25613877) · [All versions: 10.5281/zenodo.24706019](https://doi.org/10.5281/zenodo.24706019) · [Zenodo record](https://zenodo.org/records/25613877) · [한국어](README_KO.md)

**Keywords:** fullerene duals, signless Laplacian, cospectrality, line graph, adjacency--degree character, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bille, Buchstaber and Spodarev’s Conjecture 3 on the adjacency–degree character fails at every equal weight in (0, 1) for a pair of 44-vertex fullerene isomers first published by Marena (27 November 2026); the census here adds that 44 is the least order at which fullerene duals can have the same signless Laplacian spectrum. Newton’s identities turn equality of 24 power traces into equality of spectra. The Lean 4 kernel checks the trace equalities and the triangle distinction, and an exact census of 226 isomers establishes minimality. A rational Taylor bound gives a second pair with equal characters at (2t, t) for some transcendental t ∈ (1/8, 1/4), with distinct weighted spectra. The numerical comparisons accompanying Conjecture 3 use (1/2, 1/4) at orders 60, 80 and 140. The census excludes cospectrality at adjacency-to-degree ratios 2: 1, 1: 2, 3: 1 and 1: 3 through order 44. For these ratios the spectral question is open from order 46 onward. As a direct incidence-matrix corollary, the signless Laplacian cospectrality of the 24-vertex, 66-edge duals transfers to their 66-vertex line graphs, yielding a non-isomorphic pair with identical adjacency characteristic polynomial (λ + 2)⁴²det ((λ + 2)I₂₄ − (A + D)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_alchemica-fullerene-character.pdf |  | `0c92fd5901f2b572c9970ad4ab978e378a8fa71bb27713683155a37b09a8f890` | [Zenodo](https://zenodo.org/records/25613877/files/Jung_2026_alchemica-fullerene-character.pdf?download=1) |
| alchemica-fullerene-character-reproduction-1.0.3.zip |  | `55a4eff6c939a6f5554a2494e586a77c69341806df55826e7009d512a5395068` | [Zenodo](https://zenodo.org/records/25613877/files/alchemica-fullerene-character-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `FullereneCharRefutation.lean`: `'FullereneCharRefutation.g1_g2_cospectral_a_plus_d_k1_to_24' depends on axioms: [propext]`
- `fullerene_char_scan.cpp` (-O1, -O3): `C60 (F=32): spirals=169142 iso=1812 col21=0 col11=0 col12=0 col31=0 col13=0 colA=2 min_ch_gap=1.01462e-08 dt=55.2245s`
- `verify_fullerene_char_v1.py` (-ISB, -ISBO): `ALCHEMICA_FULLERENE_CHAR_VERIFIED c44_eq=True c44_555=2/0 unequal_ch_col=True c60_log_iso=5770 c60_log_diag_col=1 c60_lo`
- `verify_line_graph_extension.py` (-ISB, -ISBO): `LINE_GRAPH_EXTENSION_VERIFIED n=24 m=66 sylvester_deg=66 L_cospectral=True L_deg8_tris=2/0 distinct_control_pair=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25613877](https://doi.org/10.5281/zenodo.25613877) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25536020](https://doi.org/10.5281/zenodo.25536020) |

## Cite

```bibtex
@misc{jung24706019,
  author = {Jung, Henry Chan},
  title = {Signless Laplacian cospectrality and character collisions in (C44) fullerene duals},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613877}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
