# Non-Adjacency Deficit and Cut-Bridge Thresholds for Non-Clique Pure-Module Peeling in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25397789](https://doi.org/10.5281/zenodo.25397789) · [All versions: 10.5281/zenodo.25395476](https://doi.org/10.5281/zenodo.25395476) · [Zenodo record](https://zenodo.org/records/25397789)

**Keywords:** coalition games, average-degree-equalized payoff, pure module peeling, non-adjacency deficit, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. When a connected non-clique pure module M of size t and diameter D ≥ 2 is joined to a core C (|V| = N) by k cut-bridges on distinct attachment vertices A ⊆ V(M) (b^(ext) ≡ 1 on A), an unattached vertex y ∈ M A vetoes strict peeling (u_(y)(M) ≤ u_(y)(V)) if and only if its module-neighbor bridge sum satisfies B^(nbr)(y) ≥ ⌈(d_(M)(y) + 1)(N − t)/(N + 1)⌉. Via the exact pigeonhole identity B^nbr(y) = k - |N_M(y) ∩ A| ≥ k - d_M(y), where d̄_(M)(y) = t − 1 − d_(M)(y) is the non-adjacency deficit, every placement of k bridges is vetoed at y whenever k ≥ d̄_(M)(y) + ⌈(d_(M)(y) + 1)(N − t)/(N + 1)⌉. For a d-regular module M, this yields the sharp threshold k_(reg)(N, t, d) = (t − 1 − d) + ⌈(d + 1)(N − t)/(N + 1)⌉, which reduces to ⌈t(N − t)/(N + 1)⌉ when M = K_(t) (d̄ = 0). Method. We combine the universal k-bridge peeling identity with a pigeonhole count over non-neighbors N_M(y) and exhaustive attachment-subset enumeration. Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic) confirms 639 instances of the general veto and pigeonhole bounds across six non-clique topologies (P₄, C₅, C₆, K_(3, 3), K_(2, 2, 2), K₅ − e), 126 exhaustive attachment configurations on P₇ + K_(2, 2, 2) and C₇ + C₆, 3 adversarial B^(nbr) = 0 constructions, and 2 negative controls with zero dual-mode (-I -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| non-adjacency-deficit-cut-bridge-thresholds-reproduction-1.0.1.zip | 77,300 | `eed6870482a82eda1a98dd1ef00155116d9fda7587be0eb193c1ef6d0eae440b` | [Zenodo](https://zenodo.org/records/25397789/files/non-adjacency-deficit-cut-bridge-thresholds-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_non-adjacency-deficit-cut-bridge-thresholds.pdf](Jung_2026_non-adjacency-deficit-cut-bridge-thresholds.pdf) | 70,352 | `59e0633136fa7b2e86e73352888bbd311b3f315ac8dc7a7523a828adee12a362` | [Zenodo](https://zenodo.org/records/25397789/files/Jung_2026_non-adjacency-deficit-cut-bridge-thresholds.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_nonclique_peeling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nonclique_peeling.py` (-ISB, -ISBO): `THM1_CHECKS=639 EXHAUSTIVE_CONFIGS=126 ADV_CHECKS=3 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25397789](https://doi.org/10.5281/zenodo.25397789) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25395477](https://doi.org/10.5281/zenodo.25395477) |

## Cite

```bibtex
@misc{jung25395476,
  author = {Jung, Henry Chan},
  title = {Non-Adjacency Deficit and Cut-Bridge Thresholds for Non-Clique Pure-Module Peeling in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397789}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
