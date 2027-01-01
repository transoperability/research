# Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25642606](https://doi.org/10.5281/zenodo.25642606) · [All versions: 10.5281/zenodo.25618244](https://doi.org/10.5281/zenodo.25618244) · [Zenodo record](https://zenodo.org/records/25642606)

**Keywords:** 2-connected subgraphs, minimum degree, vertex connectivity, disjoint paths, Ozeki--Ueoro counting, polynomial-time algorithm, B2AGI, Transoperability, Theory of Transoperability, ToT, $2$-connected subgraphs, vertex-disjoint paths, prefix-bridge chain, grouped extension

## Abstract

We outline a proof strategy, with machine-checked integer inequalities and finite instance tests, for the claim that every 2-connected n-vertex simple graph G with minimum degree δ(G) ≥ 2√(n) + 8 contains a 2-connected subgraph of order ℓ for every integer ℓ ∈ {4, …, n} in O(n³) time; the graph-theoretic steps of Theorems 1–3 are at present proof sketches, and the constant 2 should be read as a target supported by the arithmetic and instances below, not as an established theorem. If completed, this would lower the leading constant in the theorem of Tian and Ye (arXiv:2612.39670v1) from 1+√(7) ≈ 3.65 to 2, approaching Kashima’s conjectured constant √(3) ≈ 1.73 (Conjecture 2 of Ozeki and Ueoro, arXiv:2608.17478v2). The proof has two cases according to the minimum total vertex count L of two disjoint (X, Y)-paths: when L ≤ r − 1, we extend a 6-vertex K_(2, 4) seed via a grouped insertion order; when L ≥ r, we build a prefix-bridge chain by extending the every-third-vertex counting method of Ozeki and Ueoro’s Lemma 5 without needing their global path-length bound. We state explicitly that the graph-theoretic arguments of Theorems 1–3 are hand proofs, while the accompanying Pure Init Lean 4 file (16 theorems, zero sorry) and independent Python verifier certify the integer inequalities, the finite threshold checks up to n = 2500, the 10-vertex reordering example, and the inductive-step instance tests. The bound is vacuous for n ≤ 17, is implied by Liu–Ning’s δ ≥ ⌈n/4⌉ + 2 for 93 values of n (largest n = 112), and first strictly beats the ceiling of Tian and Ye’s threshold at n = 25.

Open question. Open: (a) Can the gap between 2√(n) + 8 and Kashima’s conjectured √(3n) (Conjecture 2 of Ozeki and Ueoro) be closed, or lowered below 2? (b) Can the hand proofs of Theorems (in the paper)– (in the paper) be formalized directly in a graph-theory library (e.g., Mathlib)? (c) Does a sharper analysis of Kashima-type cyclic block-chains rule out other extremal families at δ = √(3n+1)-2? Start here: Examine the slack in the joint degree-sum inequality of Theorem (in the paper)(3) on the clique-plus-chain instance (n, d, r) = (266, 41, 30) from check_independent_tianye.py (Part D) to identify which degree-loss term dominates at threshold.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 2-connected-subgraphs-every-order-lowering-reproduction-1.0.2.zip | 126,424 | `4d716c0e5cf0e5b409b1175ed0937ab5bcf14c04d59db2df13e3d04836e22625` | [Zenodo](https://zenodo.org/records/25642606/files/2-connected-subgraphs-every-order-lowering-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_2-connected-subgraphs-every-order-lowering.pdf](Jung_2026_2-connected-subgraphs-every-order-lowering.pdf) | 103,069 | `09b18fe63a9d69a764c1492ee199e5ce9436d4d4dadcd31c4413e128a4a53602` | [Zenodo](https://zenodo.org/records/25642606/files/Jung_2026_2-connected-subgraphs-every-order-lowering.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `tianye_2612_39670_arith.lean`: `'TianYeKashima.tian_ye_lemma21_10vertex_witness_and_fix' depends on axioms: [propext]`
- `check_independent_tianye.py` (-ISB, -ISBO): `SUMMARY 12/12 ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25642606](https://doi.org/10.5281/zenodo.25642606) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628825](https://doi.org/10.5281/zenodo.25628825) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618245](https://doi.org/10.5281/zenodo.25618245) |

## Cite

```bibtex
@misc{jung25618244,
  author = {Jung, Henry Chan},
  title = {Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642606}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
