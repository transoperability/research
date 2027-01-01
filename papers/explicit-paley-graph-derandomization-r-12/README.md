# Explicit Paley-Graph Derandomization and r/12 VC Constant for r >= 8496

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25821157](https://doi.org/10.5281/zenodo.25821157) · [All versions: 10.5281/zenodo.25821156](https://doi.org/10.5281/zenodo.25821156) · [Zenodo record](https://zenodo.org/records/25821157)

**Keywords:** Paley graph, derandomization, Weil bound, VC dimension, disambiguation, private learning, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Moran, Shlimovich, and Yan (arXiv:2612.36889v1) derive four separations between online and private learnability from a probabilistic uniform-pattern property (Property 1) on G(N, 1/2), citing Bollobás–Thomason (1981) on Paley graphs without an explicit threshold. Using the exact degree-2 quadratic character sum −1 alongside Weil’s (1948) bound, we obtain an explicit deterministic threshold ⌊√(q)⌋ ≥ k· 2^k-1D + k (D = ⌈1/ν⌉), certify exact finite Paley thresholds (P₂₉ at t = 3, P₈₉ at t = 4), sharpen Section 5’s disambiguation VC lower bound from r/32 to r/12 for r ≥ 8496 (2.67×, with intermediate thresholds r/16 at r ≥ 21, r/14 at r ≥ 37, r/13 at r ≥ 68), and prove extremal disambiguation bounds for K_(N) and K_N (N ≥ 2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_explicit-paley-graph-derandomization-r-12.pdf |  | `6b2e7d9d9b1bd9583251e05ad5096a3d241bb85db2299654f7b99c323df23594` | [Zenodo](https://zenodo.org/records/25821157/files/Jung_2026_explicit-paley-graph-derandomization-r-12.pdf?download=1) |
| explicit-paley-graph-derandomization-r-12-reproduction-1.0.0.zip |  | `67973df329e73c1140d35a1a7521eb6fc1e9ca3d1e93fdf72411a550b3f049e1` | [Zenodo](https://zenodo.org/records/25821157/files/explicit-paley-graph-derandomization-r-12-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_paley_derandomization.c` (-O0, -O3): `T4_AMGM_TRIPLES=125`
- `verify_paley_derandomization.lean`: `'PaleyDerand.thm16_paley_quadratic_character_sum_exact' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_paley_derandomization.py` (-ISB, -ISBO): `T4_AMGM_TRIPLES=125`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821157](https://doi.org/10.5281/zenodo.25821157) |

## Cite

```bibtex
@misc{jung25821156,
  author = {Jung, Henry Chan},
  title = {Explicit Paley-Graph Derandomization and r/12 VC Constant for r >= 8496},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821157}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
