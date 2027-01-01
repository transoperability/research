# Stable extensions and stage separation in compact argumentation frameworks through order eight

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-18 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25383122](https://doi.org/10.5281/zenodo.25383122) · [All versions: 10.5281/zenodo.24766427](https://doi.org/10.5281/zenodo.24766427) · [Zenodo record](https://zenodo.org/records/25383122)

**Keywords:** abstract argumentation, compact frameworks, stable semantics, stage semantics, symmetric completion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the compact argumentation frameworks of Baumann et al., every preferred-compact framework on one through eight arguments has a stable extension, so the compact semi-stable and stable signatures coincide at those orders (Σ_(CAF)^(sem)(n) = Σ_(CAF)^(stb)(n) for 1 ≤ n ≤ 8). By contrast, preferred and stable families first diverge under preferred compactness at order seven, where a preferred singleton with non-full range coexists with three stable pairs while semi-stable and stable still agree. Symmetric completion first changes a compact stable or semi-stable family at order eight, where adding a single implicit-conflict pair completes the range of an existing conflict-free triple. At order eight, a framework with fifteen attacks realizes a compact stage family outside the compact stable, semi-stable and preferred signatures; moreover, its stage symmetric completion adds a single implicit-conflict pair and stabilizes in one step, illustrating a general co-occurrence-preservation criterion for one-step analyticity. The finite-order bounds use Richardson’s kernel theorem, finite enumeration and LRAT unsatisfiability certificates, whereas isolated-argument padding and the analyticity obstruction hold at all finite orders. The Lean 4 kernel checks selected structural lemmas and witness properties, subset enumeration checks the remaining explicit families, and a Python checker verifies the LRAT certificates. Baumann et al. gave completion and stage witnesses at orders eleven and nine, respectively, and separated the compact semi-stable and stable signatures at order twenty-one. The least order of the semi-stable separation lies between nine and twenty-one, inclusive.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| compact-argumentation-through-order-eight-reproduction-1.0.5.zip | 178,874 | `39e3cb1a0cc90d8f57863861e842b942ecaca7da09feae95e80f7020df40a032` | [Zenodo](https://zenodo.org/records/25383122/files/compact-argumentation-through-order-eight-reproduction-1.0.5.zip?download=1) |
| [Jung_2026_compact-argumentation-through-order-eight.pdf](Jung_2026_compact-argumentation-through-order-eight.pdf) | 161,860 | `b9f125762216e6d8ab0f9248a68adede2da81de71c6e1da2bad3553c1555565c` | [Zenodo](https://zenodo.org/records/25383122/files/Jung_2026_compact-argumentation-through-order-eight.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_witnesses_536_105rc1.py` (-ISB, -ISBO): `OK n1_4_afs=4165 witnesses=P,Q,H(OK) completion=Q,H(1-step) padding=P1,Q1,H1(OK) negctrl=8/8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-18 | [10.5281/zenodo.25383122](https://doi.org/10.5281/zenodo.25383122) |
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25227093](https://doi.org/10.5281/zenodo.25227093) |

## Cite

```bibtex
@misc{jung24766427,
  author = {Jung, Henry Chan},
  title = {Stable extensions and stage separation in compact argumentation frameworks through order eight},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25383122}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
