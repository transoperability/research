# Weighted Corona Products in Graph Burning: Leaf-Star Saturation, Late-Round Deficits, and Clique-Module Divergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25650594](https://doi.org/10.5281/zenodo.25650594) · [All versions: 10.5281/zenodo.25650593](https://doi.org/10.5281/zenodo.25650593) · [Zenodo record](https://zenodo.org/records/25650594)

**Keywords:** weighted graph burning, corona product, finite-leaf saturation, late-round deficit, clique module, non-expansive retraction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish exact structural thresholds for the weighted burning number b_(w)(G⊙_(w)H) of weighted corona products, where each vertex v of a connected base graph G is joined to a private module copy H_(v) via attachment edges of uniform integer weight W ≥ 1. First, we prove the universal upper bound b_(w)(G⊙_(w)H) ≤ b_(w)(G) + W for every module graph H. Second, for independent leaf-star modules H = K_m, we prove a late-round deficit principle: any schedule shorter than b_(w)(G) + W leaves at least one base vertex unburned at round b − W, forcing all m of its pendant leaves to be burned as dedicated sources that cannot assist G before round b − W. This yields sharp finite-leaf saturation b_w(G _w K_m) = b_w(G) + W whenever m ≥ b_(w)(G) + W − 1 on |V(G)| ≥ 2, together with an exact closed form for K_2 _w K_m. Third, in sharp contrast, connected clique modules H = K_(m) (m ≥ 2) stabilize immediately at b_(w)(G⊙_(w)K_(m)) = b_(w)(G⊙_(w)K₂) ≤ |V(G)|+b_(w)(G) via a non-expansive module retraction, generating an unbounded module-connectivity gap Δ_(w)(K₂; m, W) = W − 2 → ∞ as W → ∞. All theoretical bounds, non-expansive retractions, and 273 finite checks are verified by a pure-integer dual-solver audit.

Open question. For general connected modules H of weighted diameter D with m ≥ 2, does b_(w)(G⊙_(w)H) always stabilize at a finite order m₀(D) independent of W?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-corona-products-graph-burning-leaf-reproduction-1.0.0.zip | 100,040 | `a4ac5fa2802d5ddd78c90194ab911637e12985ef482f7e50696951cd42e28fe9` | [Zenodo](https://zenodo.org/records/25650594/files/weighted-corona-products-graph-burning-leaf-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_weighted-corona-products-graph-burning-leaf.pdf](Jung_2026_weighted-corona-products-graph-burning-leaf.pdf) | 89,079 | `6cf9a7ee7afc8132e8fadd5396c36bc979c0ea60e148ddff344e1e1c18845e65` | [Zenodo](https://zenodo.org/records/25650594/files/Jung_2026_weighted-corona-products-graph-burning-leaf.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25650594](https://doi.org/10.5281/zenodo.25650594) |

## Cite

```bibtex
@misc{jung25650593,
  author = {Jung, Henry Chan},
  title = {Weighted Corona Products in Graph Burning: Leaf-Star Saturation, Late-Round Deficits, and Clique-Module Divergence},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650594}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
