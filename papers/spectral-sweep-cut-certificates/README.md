# Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25651947](https://doi.org/10.5281/zenodo.25651947) · [All versions: 10.5281/zenodo.25578928](https://doi.org/10.5281/zenodo.25578928) · [Zenodo record](https://zenodo.org/records/25651947)

**Keywords:** spectral partitioning, sweep cut, normalized Laplacian, eigenvalue barrier, exact rational arithmetic, sparsest cut, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Gunluk and Oliveira (arXiv:2612.36995v1, December 2026) resolved a question of Guattery and Miller (1998) by proving that spectral sweep-cut partitioning can fail arbitrarily badly even when every eigenvector of the normalized Laplacian is allowed: they establish an Ω(n) worst-case conductance ratio on weighted graphs (Theorem 1.1) and an Ω(N^(1/6)) ratio on simple unweighted graphs (Theorem 1.2) via a subdivided multigraph construction whose explicit ratio n/88 exceeds 1 only at very large vertex counts N. In their “Future Directions” section, they highlight the tight worst-case ratio on simple unweighted graphs as an open problem. We contribute three exact results toward this problem. First, we prove an elementary eigenvalue barrier lemma (): if an eigenvector of Lx = λDx threshold-separates two equal-volume sides C₁, C₂, then λ ≤ 2max_(u)d_(cross)(u)/d(u), with equality on C_(n) × K₂. Second, using cosine-modulated double-cycle multigraphs G(n) and the subdivision reduction of Gunluk and Oliveira, we construct explicit simple unweighted graphs H(n) on N = 405,561, 1029, 3131, 13617 vertices (n = 15, 17, 21, 31, 51): a standalone exact-rational script certifies Sylvester inertia, strict placement λ₃ < B, and pointwise non-separation directly on the multigraph Laplacians of G(n), and an analytical subdivision transfer yields conductance ratios on H(n) from 98/75 ≈ 1.3067 (at N = 405) up to 3703/795 ≈ 4.6579 (at N = 13617). Third, we prove unconditionally for all odd n that any τ-odd eigenvector (under cycle reflection τ(j) = n − 1 − j) cannot threshold-separate C₁ and C₂ (ruling out λ₂ whenever λ₂ lies in the τ-odd subspace, as observed for the five certified instances), state the all-n Ω(N^(1/3)) scaling as a conjecture explaining the pointwise Davis–Kahan obstruction, and exhibit an explicit counterexample (b = 16, r = 2, s = 2, eigenvalue 12/17 < 3/4 < 15/17) refuting a naive 1 − r/D bag-internal band bound that omits inter-bag matching contributions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_spectral-sweep-cut-certificates.pdf](Jung_2026_spectral-sweep-cut-certificates.pdf) | 114,468 | `b9663b8c8ccd9c77e43ce2309649442100ea0e53380d23c5b4ec901e34a24357` | [Zenodo](https://zenodo.org/records/25651947/files/Jung_2026_spectral-sweep-cut-certificates.pdf?download=1) |
| spectral-sweep-cut-certificates-reproduction-1.0.1.zip | 137,611 | `9bb337c44972774504f806bd6161768f6a281eb22cfe19d72d284734725a1307` | [Zenodo](https://zenodo.org/records/25651947/files/spectral-sweep-cut-certificates-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_sweep_cut_certificates.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sweep_cut_certificates.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=96ed22bde35b7ed5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651947](https://doi.org/10.5281/zenodo.25651947) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578929](https://doi.org/10.5281/zenodo.25578929) |

## Cite

```bibtex
@misc{jung25578928,
  author = {Jung, Henry Chan},
  title = {Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25651947}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
