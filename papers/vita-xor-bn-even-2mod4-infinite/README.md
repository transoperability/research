# One-node control of loopless degree-six XOR networks at orders 14, 18, 22 and beyond

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.24981775](https://doi.org/10.5281/zenodo.24981775) · [All versions: 10.5281/zenodo.24770761](https://doi.org/10.5281/zenodo.24770761) · [Zenodo record](https://zenodo.org/records/24981775) · [한국어](README_KO.md)

**Keywords:** Boolean networks, XOR, controllability, circulant matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the higher-degree XOR Boolean networks considered by Fok, Wong and Ching in Section 6 of their paper, we construct a loopless network of indegree and outdegree six that is controllable from one node at every order n≡2 (mod 4) with n≥14. Exchanging two inputs in a circulant preserves the degrees and, at every order n≡2 (mod 4) with n≥22, gives an order-independent cofactor that reduces the proof to 341 modular evaluations; the orders 14 and 18 are checked directly. The Lean 4 kernel checks the circulant squaring identity, the periodic nonvanishing test, and the boundary cases at orders 14 and 18, and exact polynomial arithmetic checked the determinant and cofactor formulas at four orders. Fok, Wong and Ching give one-node constructions at degree four, and the best-case bound of Fok, Sun, Akutsu and Ching gives at most five control nodes at degree six in the model allowing loops. Uniform rank-one constructions at degrees k≡2 (mod 4) with k≥10, and one-node control at degree six for orders divisible by four, remain open here.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_vita-xor-bn-even-2mod4-infinite.pdf](Jung_2026_vita-xor-bn-even-2mod4-infinite.pdf) | 130,208 | `md5:f53cfe45af75ef4f3477072d0c27f497` | [Zenodo](https://zenodo.org/records/24981775/files/Jung_2026_vita-xor-bn-even-2mod4-infinite.pdf?download=1) |
| vita-xor-bn-even-2mod4-infinite-1.0.2.zip | 149,494 | `md5:23d796b96f863326c200c6530becdf91` | [Zenodo](https://zenodo.org/records/24981775/files/vita-xor-bn-even-2mod4-infinite-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24981775](https://doi.org/10.5281/zenodo.24981775) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24938578](https://doi.org/10.5281/zenodo.24938578) |
| 1.0.0 | 2026-12-03 | [10.5281/zenodo.24770762](https://doi.org/10.5281/zenodo.24770762) |

## Cite

```bibtex
@misc{jung24770761,
  author = {Jung, Henry Chan},
  title = {One-node control of loopless degree-six XOR networks at orders 14, 18, 22 and beyond},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24981775}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
