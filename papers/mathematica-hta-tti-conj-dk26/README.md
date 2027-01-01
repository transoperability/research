# Centroid branch majorization and the twenty-six-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25706321](https://doi.org/10.5281/zenodo.25706321) · [All versions: 10.5281/zenodo.25639675](https://doi.org/10.5281/zenodo.25639675) · [Zenodo record](https://zenodo.org/records/25706321)

**Keywords:** tree transmissions, hitting time asymmetry, total transmission irregularity, centroid branches, weak majorization, discrete optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Tamura, Palacios, and Petojević conjectured that, among trees of order n, the path P_(n) maximizes the sum D_(k) of the k largest vertex transmissions minus the k smallest, for every 1 ≤ k ≤ ⌊n/2⌋. Schubr (16 December 2026) states and proves, for every 1 ≤ k ≤ ⌊n/2⌋, a theorem determining all maximising trees, which includes the theorem below with its equality case, and credits the inequality for general k to Xie, TrureTuring, and He; we claim no priority and present this note as an independent, self-contained elementary proof and exact integer certificate for k = 26. We prove that for every tree T of order n ≥ 52, D₂₆(T) ≤ D₂₆(P_(n)), with equality if and only if T ≅ P_(n). The path values are D₂₆(P_(2m)) = 26m² − 338m and D₂₆(P_(2m + 1)) = 26m² − 312m − 169. For n ≥ 92 the two halves of the gap separate once every transmission is measured from that of a centroid c, that is, for the numbers t(v) − t(c): no tree has a smaller sum of the 26 smallest of these numbers than the path, and no tree has a larger sum of the 26 largest. The lower-sum bound follows from two exact minima, at n = 92 and n = 93, and a leaf-removal monotonicity step from order n + 2 to order n; the upper-sum bound already holds for n ≥ 73 via the centroid branch bound of the companion k = 3 paper and a quadratic inequality over all 2422 partitions of 26 into at least three parts (worst margin 300389/362 at (13, 12, 1) for n = 92). For 52 ≤ n ≤ 91, where λ(91) = 1460 < 1469 = L(P₉₁), an exact integer recursion on branch sizes shows that the maximum of D₂₆ over all non-path trees is D₂₆(P_(n)) − (n − 6), attained by attaching a leaf to the second vertex of P_(n − 1). A Python script using only integers reproduces every computation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk26-reproduction-1.0.4.zip |  | `1f5c63977a42a993e4cb82755375b1f59fb39ca97c2adb478de9fd2dd823154e` | [Zenodo](https://zenodo.org/records/25706321/files/mathematica-hta-tti-conj-dk26-reproduction-1.0.4.zip?download=1) |
| Jung_2026_mathematica-hta-tti-conj-dk26.pdf |  | `9852711dd724933fbe2820ca30c1d83b11c2f73a7fe4923bc576088a33f283d4` | [Zenodo](https://zenodo.org/records/25706321/files/Jung_2026_mathematica-hta-tti-conj-dk26.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `expected.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hta_dk26.py` (-ISB, -ISBO): `PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25706321](https://doi.org/10.5281/zenodo.25706321) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25703964](https://doi.org/10.5281/zenodo.25703964) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25702049](https://doi.org/10.5281/zenodo.25702049) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25700475](https://doi.org/10.5281/zenodo.25700475) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25639676](https://doi.org/10.5281/zenodo.25639676) |

## Cite

```bibtex
@misc{jung25639675,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the twenty-six-term transmission gap in trees},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25706321}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
