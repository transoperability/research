# Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25578929](https://doi.org/10.5281/zenodo.25578929) · [All versions: 10.5281/zenodo.25578928](https://doi.org/10.5281/zenodo.25578928) · [Zenodo record](https://zenodo.org/records/25578929)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact small-graph certificates, all-eigenvector spectral sweep-cut suboptimality, simple unweighted graphs

## Abstract

Günlük and Oliveira (arXiv:2612.36995v1, December 2026) resolved a question of Guattery and Miller (1998) by proving that spectral sweep-cut partitioning can fail arbitrarily badly even when every eigenvector of the normalized Laplacian is allowed: they establish an Ω(n) worst-case conductance ratio on weighted graphs (Theorem 1.1) and an Ω(N^(1/6)) ratio on simple unweighted graphs (Theorem 1.2) via a subdivided multigraph construction whose explicit ratio n/88 exceeds 1 only at very large vertex counts N. They highlight the tight worst-case ratio on simple unweighted graphs as an open problem (p. 16). We contribute three exact results toward this problem. First, we prove an elementary eigenvalue barrier lemma (): if an eigenvector of Lx = λDx threshold-separates two equal-volume sides C₁, C₂, then λ ≤ 2max_(u)d_(cross)(u)/d(u), with equality on C_(n) × K₂. Second, using cosine-modulated double-cycle multigraphs and the subdivision lemma of Günlük and Oliveira, we construct explicit simple unweighted graphs on N = 405,561, 1029, 3131, 13617 vertices (n = 15, 17, 21, 31, 51) and certify in exact rational arithmetic—via Sylvester inertia and exact residual/gap bounds on the actual graph Laplacians—that every eigenvector threshold cut has conductance at least 98/75 ≈ 1.3067 (at N = 405) up to 3703/795 ≈ 4.6579 (at N = 13617) times the optimal conductance. To our knowledge, no prior explicit small-graph certificate was found in arXiv and Zenodo as of December 2026. Third, we prove non-separation for the σ-odd eigenvector λ₂ for all odd n, state the all-n Ω(N^(1/3)) scaling as a conjecture explaining the pointwise Davis–Kahan obstruction, and exhibit an explicit counterexample (b = 16, r = 2, s = 2, eigenvalue 12/17 < 3/4 < 15/17) showing that a naive 1 − r/D bag-internal band bound omits the inter-bag term −2s/D.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_spectral-sweep-cut-certificates.pdf](Jung_2026_spectral-sweep-cut-certificates.pdf) | 104,842 | `2c69116781d1543ae0a6d3bb2e65104287007101a84648de6d2eab3949b47c91` | [Zenodo](https://zenodo.org/records/25578929/files/Jung_2026_spectral-sweep-cut-certificates.pdf?download=1) |
| spectral-sweep-cut-certificates-reproduction-1.0.0.zip | 120,545 | `ad119f1a304b55fa8a99ddb1516e60ed15b6bbe72422f3f03c705442d0ae856d` | [Zenodo](https://zenodo.org/records/25578929/files/spectral-sweep-cut-certificates-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_sweep_cut_certificates.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sweep_cut_certificates.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=e40dd00ef43639c9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578929](https://doi.org/10.5281/zenodo.25578929) |

## Cite

```bibtex
@misc{jung25578928,
  author = {Jung, Henry Chan},
  title = {Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25578929}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
