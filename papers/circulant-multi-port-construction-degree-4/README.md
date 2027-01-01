# Circulant Multi-Port Construction and Degree-4 Inapproximability for Edge-Disjoint Stable Roommates

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25825524](https://doi.org/10.5281/zenodo.25825524) · [All versions: 10.5281/zenodo.25825523](https://doi.org/10.5281/zenodo.25825523) · [Zenodo record](https://zenodo.org/records/25825524)

**Keywords:** stable roommates, edge-disjoint stable matchings, circulant gadget, preference list length, inapproximability, trichotomy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Replacing the 2-port K_(k, k) gadget of Antony and Borse (arXiv:2612.40845v1) with a 2m_(v)-port k-regular circulant bipartite gadget L_(m_(v), k)(v) (m_(v) = max (deg_(G)(v), k)) eliminates all coupling-edge matches via a single doubled-rank monotonicity argument for every m_(v) ≥ k ≥ 3. This drops their Corollary 19 preference list length directly from Δ ≤ 3c + ⌈√(2c) ⌉ to Δ ≤ c + 2 (all lists in {c + 1, c + 2}, uniformly c + 2 when δ(G) ≥ c + 1), transfers directly to < 3 inapproximability at Δ ≤ 4 and to ties, and yields an exact 1-port trichotomy OPT ∈ {1, 2, k}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_circulant-multi-port-construction-degree-4.pdf |  | `19230a83041538e2df41a1b412d6d30149fa726f8be2fb01538eeea28d7c9a24` | [Zenodo](https://zenodo.org/records/25825524/files/Jung_2026_circulant-multi-port-construction-degree-4.pdf?download=1) |
| circulant-multi-port-construction-degree-4-reproduction-1.0.0.zip |  | `adf2d61a0507065a8c933551b16d60c465d18810c3fd0c3e45c6f2c584df57ab` | [Zenodo](https://zenodo.org/records/25825524/files/circulant-multi-port-construction-degree-4-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_circulant_sri.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_circulant_sri.lean`: `'DisjointStableRoommatesCollapse.thm16_H7_odd_cubic_mid_gadget' depends on axioms: [propext]`
- `verify_circulant_sri.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825524](https://doi.org/10.5281/zenodo.25825524) |

## Cite

```bibtex
@misc{jung25825523,
  author = {Jung, Henry Chan},
  title = {Circulant Multi-Port Construction and Degree-4 Inapproximability for Edge-Disjoint Stable Roommates},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825524}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
