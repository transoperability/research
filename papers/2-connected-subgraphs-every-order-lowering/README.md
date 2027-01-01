# Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25683389](https://doi.org/10.5281/zenodo.25683389) · [All versions: 10.5281/zenodo.25618244](https://doi.org/10.5281/zenodo.25618244) · [Zenodo record](https://zenodo.org/records/25683389)

**Keywords:** 2-connected subgraphs, minimum degree, vertex connectivity, disjoint paths, Ozeki--Ueoro counting, polynomial-time algorithm, B2AGI, Transoperability, Theory of Transoperability, ToT, $2$-connected subgraphs, vertex-disjoint paths, prefix-bridge chain, grouped extension, Kashima conjecture

## Abstract

We outline a proof strategy, with machine-checked integer inequalities and finite instance tests, for the claim that every 2-connected n-vertex simple graph G with minimum degree δ(G) ≥ 2√(n) + 8 contains a 2-connected subgraph of order ℓ for every integer ℓ ∈ {4, …, n} in O(n³) time; the graph-theoretic steps of Theorems 1–3 are at present proof sketches, and the constant 2 should be read as a target supported by the arithmetic and instances below, not as an established theorem. If completed, this would lower the leading constant in the theorem of Tian and Ye (arXiv:2612.39670v1) from 1+√(7) ≈ 3.65 to 2, approaching Kashima’s conjectured constant √(3) ≈ 1.73 (Conjecture 2 of Ozeki and Ueoro, arXiv:2608.17478v2). The proof has two cases according to the minimum total vertex count L of two disjoint (X, Y)-paths: when L ≤ r − 1, we extend a 6-vertex K_(2, 4) seed via a grouped insertion order; when L ≥ r, we build a prefix-bridge chain by extending the every-third-vertex counting method of Ozeki and Ueoro’s Lemma 5 without needing their global path-length bound. We state explicitly that the graph-theoretic arguments of Theorems 1–3 are hand-proof sketches, while the accompanying Pure Init Lean 4 file (16 theorems, zero sorry) and independent Python verifier check the integer inequalities (with Theorem 13 encoding an earlier n + 4 form and Theorems 3 and 8 encoding arithmetic thresholds only), the finite threshold checks up to n = 2500, the 10-vertex reordering example, and the inductive-step instance tests. The bound is vacuous for n ≤ 17, is implied by Liu–Ning’s δ ≥ ⌈n/4⌉ + 2 for 93 values of n (largest n = 112), and first strictly beats the ceiling of Tian and Ye’s threshold at n = 25.

Open question. Open: (a) Can the gap between 2√(n) + 8 and Kashima’s conjectured √(3n) (Conjecture 2 of Ozeki and Ueoro) be closed, or lowered below 2? (b) Can the hand proofs of Theorems (in the paper)– (in the paper) be formalized directly in a graph-theory library (e.g., Mathlib)? (c) Does a sharper analysis of Kashima-type cyclic block-chains rule out other extremal families at δ = √(3n+1)-2? Start here: Examine the ordered bridge chain on the clique-plus-chain instance (n, d, r) = (266, 41, 30) from check_independent_tianye.py (Part D).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 2-connected-subgraphs-every-order-lowering-reproduction-1.0.4.zip |  | `8e103199548541ca141c5e5c5a1b1eced3fdb05f7a0d05fb81fc70d943badce0` | [Zenodo](https://zenodo.org/records/25683389/files/2-connected-subgraphs-every-order-lowering-reproduction-1.0.4.zip?download=1) |
| Jung_2026_2-connected-subgraphs-every-order-lowering.pdf |  | `38ceda7d94422da3064d26446cfe2040e7fed95d2185406657ca5f1be4b0425e` | [Zenodo](https://zenodo.org/records/25683389/files/Jung_2026_2-connected-subgraphs-every-order-lowering.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `tianye_2612_39670_arith.lean`: `'TianYeKashima.tian_ye_lemma21_10vertex_witness_and_fix' depends on axioms: [propext]`
- `check_independent_tianye.py` (-ISB, -ISBO): `SUMMARY 12/12 ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25683389](https://doi.org/10.5281/zenodo.25683389) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25663754](https://doi.org/10.5281/zenodo.25663754) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25642606](https://doi.org/10.5281/zenodo.25642606) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628825](https://doi.org/10.5281/zenodo.25628825) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618245](https://doi.org/10.5281/zenodo.25618245) |

## Cite

```bibtex
@misc{jung25618244,
  author = {Jung, Henry Chan},
  title = {Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25683389}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
