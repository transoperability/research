# Cell-by-Cell Sequential Sampling and Reduced-Boundary Amplification of Intercalate, Transversal, and Orthogonal-Mate Bias in Latin Squares

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25668961](https://doi.org/10.5281/zenodo.25668961) · [All versions: 10.5281/zenodo.25638230](https://doi.org/10.5281/zenodo.25638230) · [Zenodo record](https://zenodo.org/records/25668961)

**Keywords:** Latin squares, cell-by-cell sampling, reduced Latin squares, intercalates, transversals, orthogonal mates, B2AGI, Transoperability, Theory of Transoperability, ToT, orthogonal mates.\endsloppypar

## Abstract

Row-by-row sequential uniform sampling P_(seq) of normalized Latin squares ℒ₀(n) (fixed first row) induces systematic isotopy-class bias on intercalates I(L) and transversals T(L) for n ≥ 4. We investigate how this bias transforms under two structural assumption changes: (i) refining the sampling granularity from row-by-row (P_(seq)) to row-major cell-by-cell sequential uniform sampling with a completion oracle (P_(cell)), and (ii) strengthening the normalization boundary from ℒ₀(n) to the space of reduced Latin squares ℛ(n) (both first row and first column fixed). For all n ≥ 4, we prove that P_(cell) diverges from P_(seq) already in row 1; in particular, for all n ≥ 5, P_(cell) strictly overweights the 2-cycle-starting prefix {L_(1, 0) = 1, L_(1, 1) = 0} with probability (n − 1)⁻² > D_(n − 2)/D_(n). By exact computation for n ∈ {4, 5} under this completable-oracle rule, P_(cell) amplifies weight concentration on ℒ₀(n): the max /min square-weight ratio doubles from 2 to 4 at n = 4 and jumps from 13/6 to 18 at n = 5, while full-space χ²(P∥U) divergence more than triples at n = 5 (1965/20449 to 720119/2239488). Under the reduced boundary ℛ(4), P_(cell)^(ℛ) collapses back to P_(seq)^(ℛ), whereas on ℛ(5) it nearly doubles the uniform frequency of the cyclic group class ℤ₅—whose members admit orthogonal mates in ℒ₀(5) (no reduced square of order 4 or 5 admits a reduced mate inside ℛ(n))—from 3/28 (10.71%) to 29/144 (20.14%), raising isotopy χ² divergence more than twenty-one-fold (961/226875 ≈ 0.00424 to 361/3888 ≈ 0.09285). By contrast, a naive local rule that draws uniformly from row- and column-available symbols and restarts on dead ends gives a conditional ℤ₅ frequency of only 106/1591 ≈ 6.66% on ℛ(5), reversing the direction of the bias.

Open question. At order n = 6 (22 isotopy classes, |ℛ(6)| = 9408), do the isotopy-class bias direction and reduced-boundary amplification under P_(cell) persist?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cell-by-cell-sequential-sampling-reduced-reproduction-1.0.1.zip |  | `e1a2bb9fdefccc5359d3c5c0dfea130eb8af3e573ddf8c4f2cb3f4c0be49c261` | [Zenodo](https://zenodo.org/records/25668961/files/cell-by-cell-sequential-sampling-reduced-reproduction-1.0.1.zip?download=1) |
| Jung_2026_cell-by-cell-sequential-sampling-reduced.pdf |  | `21bb1df53ee753dc4861a5738c62dfd43b116c2a1f1fa3a7c26f8768b88ec206` | [Zenodo](https://zenodo.org/records/25668961/files/Jung_2026_cell-by-cell-sequential-sampling-reduced.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CELL_VS_ROW_PASS L0_4_cell_Z4=31/36 L0_5_cell_Z5=1561/10368 R_5_cell_Z5=29/144 R_5_mate_same=0 R_5_naive_Z5=106/1591 L0_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668961](https://doi.org/10.5281/zenodo.25668961) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638231](https://doi.org/10.5281/zenodo.25638231) |

## Cite

```bibtex
@misc{jung25638230,
  author = {Jung, Henry Chan},
  title = {Cell-by-Cell Sequential Sampling and Reduced-Boundary Amplification of Intercalate, Transversal, and Orthogonal-Mate Bias in Latin Squares},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668961}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
