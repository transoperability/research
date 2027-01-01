# Undirected XOR Boolean networks with degrees of one parity are not controllable from one scalar input

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25213661](https://doi.org/10.5281/zenodo.25213661) · [All versions: 10.5281/zenodo.24710259](https://doi.org/10.5281/zenodo.24710259) · [Zenodo record](https://zenodo.org/records/25213661) · [한국어](README_KO.md)

**Keywords:** XOR Boolean networks, minimal controllability, Krylov matrices, regular graphs, alternating forms, finite fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Consider a simple undirected graph on at least three vertices with all degrees of the same parity. Over the binary field, one scalar control signal cannot make its adjacency dynamics controllable, even if the signal reaches several vertices. Version 1.0.2 extends the coordinate-input bounds to every binary input vector. For even input weight the Krylov subspace is self-orthogonal and its dimension is at most half the order. For odd weight the rank bound depends on the common degree parity. The archive includes exhaustive checks of 131,262 graph and nonzero input pairs on three through six vertices, coordinate checks through seven vertices, and invariant-factor tests. Previous version: https://doi.org/10.5281/zenodo.24976375.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_vita-xor-bn-symplectic-bound.pdf](Jung_2026_vita-xor-bn-symplectic-bound.pdf) | 140,770 | `e6f89e6134f832892d38faaa4ec5f69836a2784f0fd1bc98f5bd81e3f1b6806d` | [Zenodo](https://zenodo.org/records/25213661/files/Jung_2026_vita-xor-bn-symplectic-bound.pdf?download=1) |
| vita-xor-bn-symplectic-bound-reproduction-1.0.2.zip | 163,032 | `b5f6ce6eebd324c5faf9e6564ac655f4ffbf0ecf54f1fbe118d3ffa1b719023b` | [Zenodo](https://zenodo.org/records/25213661/files/vita-xor-bn-symplectic-bound-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `certificates/r2_vita_xor_bn.py`: `compiled, no output`
- `certificates/verify_symplectic_cert.py`: `compiled, no output`
- `verification/replay_dense_krylov_20261201.py`: `compiled, no output`
- `verification/verify_binary_input_bound.py`: `compiled, no output`
- `verification/verify_vita_witnesses.py`: `compiled, no output`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25213661](https://doi.org/10.5281/zenodo.25213661) |

## Cite

```bibtex
@misc{jung24710259,
  author = {Jung, Henry Chan},
  title = {Undirected XOR Boolean networks with degrees of one parity are not controllable from one scalar input},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25213661}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
