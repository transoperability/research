# Reflexive-Transitive (Preorder) Non-Contingency on Finite Kripke Frames: Preorder Rigidity, Universal S4 Interdefinability, Bell-Number S5 Characterization, and Depth-1 Collapse Duality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25313800](https://doi.org/10.5281/zenodo.25313800) · [All versions: 10.5281/zenodo.25313799](https://doi.org/10.5281/zenodo.25313799) · [Zenodo record](https://zenodo.org/records/25313800)

**Keywords:** non-contingency logic, Kripke frames, preorders, S4 interdefinability, Bell numbers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the reflexive-transitive (preorder) non-contingency operator Δ^(*) on Kripke frames 𝔉 = (W, R), where w ⊨ Δ^(*)φ holds if and only if φ is constant on the reflexive-transitive reachability cone R^(*)(w) = {w} ∪ {v ∈ W: wR⁺v}. We prove six exact structural theorems and verify every finite statement exhaustively across all 66, 066 labeled Kripke frames of cardinality n ∈ {1, 2, 3, 4} using a deterministic pure-integer verifier. First, unlike transitive-closure non-contingency (which undergoes a second-stage quotient collapse on low-degree worlds), Δ^(*) exhibits exact preorder rigidity: two frames on W induce the same unary operator Δ^(*) if and only if they have the same preorder closure R^(*), giving an exact bijection with labeled preorders (finite Alexandroff topologies), enumerated by 1, 4, 29, 355 for n = 1, 2, 3, 4. Second, on every Kripke frame of arbitrary cardinality, □^(*)φ ↔ (φ ∧ Δ^(*)φ) is universally valid (yielding universal S4 interdefinability), positive introspection Δ^(*)φ → Δ^(*)Δ^(*)φ is universally valid, and the entire iteration hierarchy collapses at depth 2: Δ^(*)^(k)φ ↔ Δ^(*)²φ for all k ≥ 2 without exception. Third, 𝔉 ⊨ Δ^(*)Δ^(*)p holds if and only if R^(*) is symmetric (an equivalence relation, i.e., an S5 frame), enumerated at the preorder quotient level by the Bell numbers B_(n) = 1, 2, 5, 15 (2, 8, 176, 27, 008 labeled frames). Fourth, on finite frames, depth-1 collapse 𝔉 ⊨ Δ^(*)²p ↔ Δ^(*)p holds if and only if every non-sink world (|R^(*)(w)| ≥ 2) reaches a singleton sink (|R^(*)(u)| = 1), holding on 1, 3, 22, 277 preorders (2, 12, 272, 24, 528 frames); the exact intersection of the S5 class and the depth-1 collapse class consists solely of the 2^(n) diagonal-only frames (R ⊆ id_(W)). Fifth, we give exact pointwise coincidence criteria for Δ^(*)≡_(𝔉)Δ (2, 9, 78, 1, 136 frames) and Δ^(*)≡_(𝔉)Δ^(tr) (2, 12, 350, 48, 264 frames), completing a unified five-closure synthesis across R^(≠), R, R⁺, R^(tr), and R^(*).
Open question. Limitations and Open Questions: Theorem 4.2(i) assumes finiteness so that every world reaches a sink cluster (on infinite frames an infinite ascending chain with no sink cluster can still refute Delta*2p -> Delta*p); natural next problems include extending Theorem 4.2(i) to arbitrary, possibly infinite, frames via well-foundedness / cofinality conditions, and characterising the two-variable modal fragments of Delta* between S4 and S5. Start from: verification/verify_preorder_contingency.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_preorder-contingency.pdf](Jung_2026_preorder-contingency.pdf) | 113,111 | `md5:cabc66c58b4424e2cfede45c26f4fa0e` | [Zenodo](https://zenodo.org/records/25313800/files/Jung_2026_preorder-contingency.pdf?download=1) |
| preorder-contingency-reproduction-1.0.0.zip | 123,723 | `md5:3b001fa1f0282a2a202af52d5617be2c` | [Zenodo](https://zenodo.org/records/25313800/files/preorder-contingency-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `preorder_contingency.tex`, `verify_preorder_contingency.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313800](https://doi.org/10.5281/zenodo.25313800) |

## Cite

```bibtex
@misc{jung25313799,
  author = {Jung, Henry Chan},
  title = {Reflexive-Transitive (Preorder) Non-Contingency on Finite Kripke Frames: Preorder Rigidity, Universal S4 Interdefinability, Bell-Number S5 Characterization, and Depth-1 Collapse Duality},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25313800}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
