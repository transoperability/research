# Centroid branch majorization and the twenty-one-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25864388](https://doi.org/10.5281/zenodo.25864388) · [All versions: 10.5281/zenodo.25639578](https://doi.org/10.5281/zenodo.25639578) · [Zenodo record](https://zenodo.org/records/25864388)

**Keywords:** tree transmissions, hitting time asymmetry, centroid branches, weak majorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Tamura, Palacios, and Petojević conjectured that, among trees of order n, the path P_(n) maximizes the sum D_(k) of the k largest vertex transmissions minus the k smallest, for every 1 ≤ k ≤ ⌊n/2⌋. The inequality for general k was subsequently recorded by Schubr, who attributes proofs of it to Xie, TrureTuring, and He, gives a further derivation, and determines the equality cases: for k ≥ 2 only the path, apart from two additional trees at (n, k) = (6, 3). The present note gives an independent centroid-branch proof for k = 21 of this inequality and its equality case, n ≥ 42, and adds quantitative information: the separation of the two partial sums from n ≥ 61 and the exact non-path gap n − 6 for 42 ≤ n ≤ 60. The path values are D₂₁(P_(2m)) = 21m² − 221m and D₂₁(P_(2m + 1)) = 21m² − 200m − 100. For n ≥ 61 the two halves of the gap separate once every transmission is measured from that of a centroid c, that is, for the numbers t(v) − t(c): no tree has a smaller sum of the 21 smallest of these numbers than the path, and no tree has a larger sum of the 21 largest (the upper sum already separates from n = 52, so the threshold 61 is set by the lower sum). The lower-sum bound follows from two exact minima, at n = 61 and n = 62, and a leaf-removal step from order n + 2 to order n; the upper-sum bound follows from the centroid branch bound of the companion k = 3 paper and a quadratic inequality for the allocations of the 21 upper vertices. For 42 ≤ n ≤ 60 the lower sum alone can drop below that of the path, and we compute the exact maximum of D₂₁ over all non-path trees by an integer recursion on branch sizes; it is D₂₁(P_(n)) − (n − 6) at each of these orders, attained by attaching a leaf to the second vertex of P_(n − 1). A Python script using only integers repeats every computation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk21-reproduction-1.0.10.zip | 117,495 | `1f9e23731f55daca1261bb48926fcff8fe4f1c99773cbb0898ca45ebf7df736d` | [Zenodo](https://zenodo.org/records/25864388/files/mathematica-hta-tti-conj-dk21-reproduction-1.0.10.zip?download=1) |
| [Jung_2026_mathematica-hta-tti-conj-dk21.pdf](Jung_2026_mathematica-hta-tti-conj-dk21.pdf) | 96,732 | `78fb04ad0b70b0ca4c017af894bcb858cb92ac7b19caeb1f0ec36e3012dfe832` | [Zenodo](https://zenodo.org/records/25864388/files/Jung_2026_mathematica-hta-tti-conj-dk21.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `expected.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hta_dk21.py` (-ISB, -ISBO): `PASS`
- `verify_n0_table.py` (-ISB, -ISBO): `N0_TABLE_PASS k=2..25`
- `verify_witness.py` (-ISB, -ISBO): `W_WITNESS_PASS cases=996004 leaf_cases=57860 boundary_fails=6103`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2027-01-01 | [10.5281/zenodo.25864388](https://doi.org/10.5281/zenodo.25864388) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25734206](https://doi.org/10.5281/zenodo.25734206) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25729706](https://doi.org/10.5281/zenodo.25729706) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25728186](https://doi.org/10.5281/zenodo.25728186) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25722001](https://doi.org/10.5281/zenodo.25722001) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25711675](https://doi.org/10.5281/zenodo.25711675) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25704583](https://doi.org/10.5281/zenodo.25704583) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25702581](https://doi.org/10.5281/zenodo.25702581) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25701377](https://doi.org/10.5281/zenodo.25701377) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25700381](https://doi.org/10.5281/zenodo.25700381) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25639579](https://doi.org/10.5281/zenodo.25639579) |

## Cite

```bibtex
@misc{jung25639578,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the twenty-one-term transmission gap in trees},
  year = {2027},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25864388}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
