# Burning Numbers of Weighted Corona Products of Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25693765](https://doi.org/10.5281/zenodo.25693765) · [All versions: 10.5281/zenodo.25650593](https://doi.org/10.5281/zenodo.25650593) · [Zenodo record](https://zenodo.org/records/25693765)

**Keywords:** weighted graph burning, corona product, finite-leaf saturation, late-round deficit, clique module, non-expansive retraction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish exact structural thresholds for the weighted burning number b_(w)(G⊙_(w)H) of weighted corona products, where each vertex v of a connected base graph G is joined to a private module copy H_(v) via attachment edges of uniform integer weight W ≥ 1. First, we prove the universal upper bound b_(w)(G⊙_(w)H) ≤ b_(w)(G) + W for every module graph H. Second, for independent leaf-star modules H = K_m, we prove a late-round deficit principle: any schedule shorter than b_(w)(G) + W leaves at least one base vertex unburned at round b − W, forcing all m of its pendant leaves to be burned as dedicated sources that cannot assist G before round b − W. This yields sharp finite-leaf saturation b_w(G _w K_m) = b_w(G) + W whenever m ≥ b_(w)(G) + W − 1 on |V(G)| ≥ 2, together with an exact closed form for K_2 _w K_m. Third, in sharp contrast, connected clique modules H = K_(m) (m ≥ 2) stabilize immediately at b_(w)(G⊙_(w)K_(m)) = b_(w)(G⊙_(w)K₂) ≤ |V(G)|+b_(w)(G) via a non-expansive module retraction, generating an unbounded module-connectivity gap: for W ≥ 3 and m ≥ W + 1 one has b_w(K_2 _w K_m) - b_w(K_2 _w K_m) = W-2, which tends to infinity with W. All theoretical bounds, non-expansive retractions, and 273 finite checks are verified by a pure-integer dual-solver audit.

Open question. For a nested family of connected modules H_(m) of weighted diameter at most D, when does b_(w)(G⊙_(w)H_(m)) stabilize at a finite order m₀? (Boundedness independent of W and m already holds: placing one source in each module in rounds 1, …, n and burning G afterwards gives b_(w)(G⊙_(w)H) ≤ min (b_(w)(G) + W, n + max (D, b_(w)(G))) for every connected H of diameter D. If there are non-expansive retractions H_(m + 1) → H_(m) fixing H_(m) for all m ≥ m₀, then m ↦ b_(w)(G⊙_(w)H_(m)) is …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-corona-products-graph-burning-leaf-reproduction-1.0.3.zip |  | `96dedd69b4a8bc29bdbc18508c79be218e3ca1f3b304bc0f0812e43add795a93` | [Zenodo](https://zenodo.org/records/25693765/files/weighted-corona-products-graph-burning-leaf-reproduction-1.0.3.zip?download=1) |
| Jung_2026_weighted-corona-products-graph-burning-leaf.pdf |  | `aef30fe2ea395937eb8f5d47e24796c08c0e794399a5a04831da4c8ff1261a17` | [Zenodo](https://zenodo.org/records/25693765/files/Jung_2026_weighted-corona-products-graph-burning-leaf.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25693765](https://doi.org/10.5281/zenodo.25693765) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25679410](https://doi.org/10.5281/zenodo.25679410) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25667923](https://doi.org/10.5281/zenodo.25667923) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25650594](https://doi.org/10.5281/zenodo.25650594) |

## Cite

```bibtex
@misc{jung25650593,
  author = {Jung, Henry Chan},
  title = {Burning Numbers of Weighted Corona Products of Graphs},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25693765}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
