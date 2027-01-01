# Loopless regular XOR Boolean networks on 4t nodes and their minimal number of control nodes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.24991507](https://doi.org/10.5281/zenodo.24991507) · [All versions: 10.5281/zenodo.24991506](https://doi.org/10.5281/zenodo.24991506) · [Zenodo record](https://zenodo.org/records/24991507) · [한국어](README_KO.md)

**Keywords:** Boolean networks, circulant matrices, controllability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fok, Wong and Ching (arXiv:2611.08101) built XOR Boolean networks with k-regular dependency graphs that are controllable from one node for k=3, k=4 and k=n-1, and named k≥ 5 as a direction for further work; each of their networks has a self-loop at every node. We treat the loopless case on n=4t nodes. For every t≥ 1 and every degree 1≤ k≤ 4t-2 we give an explicit loopless k-regular circulant A in which the cyclic shift is a polynomial in A over F_2, so that one control node suffices; at k=4t-1 the only loopless network is the complete graph, and a dimension count shows that it needs 4t-1 control nodes. Both arguments are short computations with circulant matrices and are given in full. A standard-library Python program builds all 288 circulants with n≤ 48, computes their Krylov rank and solves for the shift polynomial, so one-node control at these orders also rests on explicit, checked networks; for the complete graph with n≤ 24 it confirms that a single node reaches only a plane. Orders not divisible by four remain open for general k.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_loopless-regular-xor-boolean-networks-on.pdf](Jung_2026_loopless-regular-xor-boolean-networks-on.pdf) | 119,467 | `md5:578eff298a40725d006c275b611cbb4c` | [Zenodo](https://zenodo.org/records/24991507/files/Jung_2026_loopless-regular-xor-boolean-networks-on.pdf?download=1) |
| loopless-regular-xor-boolean-networks-on-1.0.0.zip | 26,307 | `md5:c0a1f6b985960221c2ea5758f6de2fc6` | [Zenodo](https://zenodo.org/records/24991507/files/loopless-regular-xor-boolean-networks-on-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24991507](https://doi.org/10.5281/zenodo.24991507) |

## Cite

```bibtex
@misc{jung24991506,
  author = {Jung, Henry Chan},
  title = {Loopless regular XOR Boolean networks on 4t nodes and their minimal number of control nodes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24991507}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
