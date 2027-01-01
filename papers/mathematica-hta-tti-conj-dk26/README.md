# Centroid branch majorization and the twenty-six-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25639676](https://doi.org/10.5281/zenodo.25639676) · [All versions: 10.5281/zenodo.25639675](https://doi.org/10.5281/zenodo.25639675) · [Zenodo record](https://zenodo.org/records/25639676)

**Keywords:** tree transmissions, hitting time asymmetry, centroid branches, weak majorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Tamura, Palacios, and Petojević conjectured that, among trees of order n, the path P_(n) maximizes the sum D_(k) of the k largest vertex transmissions minus the k smallest, for every 1 ≤ k ≤ ⌊n/2⌋. We prove the case k = 26 for every order n ≥ 52: D₂₆(T) ≤ D₂₆(P_(n)), with equality if and only if T ≅ P_(n). The path values are D₂₆(P_(2m)) = 26m² − 338m and D₂₆(P_(2m + 1)) = 26m² − 312m − 169. For n ≥ 92 the two halves of the gap separate: no tree has a smaller lower sum than the path, and no tree has a larger upper sum. The first statement follows from two exact minima, at n = 92 and n = 93, and a leaf-removal step from order n + 2 to order n; the second follows from the centroid branch bound of the companion k = 3 paper and a quadratic inequality for the allocations of the 26 upper vertices. For 52 ≤ n ≤ 91 the lower sum alone can drop below that of the path, and we compute the exact maximum of D₂₆ over all non-path trees by an integer recursion on branch sizes; it is D₂₆(P_(n)) − (n − 6) at each of these orders. A Python script using only integers repeats every computation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk26-reproduction-1.0.0.zip | 92,145 | `9365d68e43c98dee424a7057d220e1a98562ca66639a5d3b401e3f6e49e8fa0e` | [Zenodo](https://zenodo.org/records/25639676/files/mathematica-hta-tti-conj-dk26-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_mathematica-hta-tti-conj-dk26.pdf](Jung_2026_mathematica-hta-tti-conj-dk26.pdf) | 82,289 | `4edf7e88ba95b9e0236c0e66a1fdffa2a926c2c3370091760de57fd30de22d62` | [Zenodo](https://zenodo.org/records/25639676/files/Jung_2026_mathematica-hta-tti-conj-dk26.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `expected.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hta_dk26.py` (-ISB, -ISBO): `PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25639676](https://doi.org/10.5281/zenodo.25639676) |

## Cite

```bibtex
@misc{jung25639675,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the twenty-six-term transmission gap in trees},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639676}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
