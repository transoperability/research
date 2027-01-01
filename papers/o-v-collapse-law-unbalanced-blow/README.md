# An O(|V|) Collapse Law for Unbalanced Blow-Ups of C4-Free Graphs: Exact f-Vector, Generating Function, Defect, Sharpness, Zero-Defect Criterion, and Codegree Correction

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25552276](https://doi.org/10.5281/zenodo.25552276) · [All versions: 10.5281/zenodo.25431665](https://doi.org/10.5281/zenodo.25431665) · [Zenodo record](https://zenodo.org/records/25552276)

**Keywords:** neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, f-vector collapse, Euler characteristic, bounded codegree, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a finite simple loopless graph G = (V, E) with |V| = n, |E| = m, and δ(G) ≥ 1, the unbalanced blow-up G(k) (k = (k_(v))_(v ∈ V) ∈ ℤ_(≥ 1)^(V)) replaces each vertex v ∈ V with an independent set I_(v) of size k_(v) and joins I_(u) completely to I_(v) whenever {u, v} ∈ E. Generalizing the face-sum formula for unbalanced blow-ups requires summing over all faces of the open-neighborhood complex 𝒩(G). Here we prove that when G is C₄-free, every invariant collapses to an exact O(|V|) sum over vertices alone. Writing d_(v) = |N_(G)(v)| and d_(v)(k) = ∑_(u ∈ N_(G)(v))k_(u), we establish: (i) e_r(G(k))=∑_v∈ Vd_v(k)r-∑_u∈ V(d_u-1)C(k_u,r) for all 1 ≤ r ≤ Δ_(k); (ii) F(G(k),a)=∑_v∈ Va+d_v(k)-1d_v(k)-1-∑_u∈ V(d_u-1)a+k_u-1k_u-1 with ordinary generating function Φ_(G(k))(z) = ∑_(v ∈ V)(1 − z)^(−d_(v)(k)) − ∑_(u ∈ V)(d_(u) − 1)(1 − z)^(−k_(u)) − 2(n − m); (iii) an exact O(|V|) closed form for the upper-bound defect D(G(k), â) = UB(G(k), â) − F(G(k), â) and universal Euler-characteristic recovery χ(𝒩(G(k))) = 2(n − m); and (iv) sharpness on C₄, where the formula exceeds F(C₄, â) by exactly 2(â − 1) for every â ≥ 1. In this revised version (1.0.1-rc1), we add two post-release results: a complete zero-defect characterization showing that for â ≥ 2, D(G(k), â) = 0 if and only if G(k) is C₄-free (and for a C₄-free base, every vertex with k_(u) ≥ 2 is a leaf whose neighbor has k_(v) = 1), and an exact bounded-codegree correction yielding O_(t)(n + c₄(G)) terms given the 4-cycle list (specializing to 2c₄(G) pair products when G is K_(2, 3)-free). All results are verified by dual-mode, zero-assert pure-integer/rational computation (156 collapse checks plus 1,628 exhaustive graph-and-weight correction cases, 0 failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| o-v-collapse-law-unbalanced-blow-reproduction-1.0.2.zip |  | `850dadab22b3644cd2a0fc8301719734713a1a6c5eed4d972767938deffbef1f` | [Zenodo](https://zenodo.org/records/25552276/files/o-v-collapse-law-unbalanced-blow-reproduction-1.0.2.zip?download=1) |
| Jung_2026_o-v-collapse-law-unbalanced-blow.pdf |  | `a7389412936264199478961f0e6506b2273df6eaa71b78b7382839bdc623e93b` | [Zenodo](https://zenodo.org/records/25552276/files/Jung_2026_o-v-collapse-law-unbalanced-blow.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_codegree_correction.py`, `verify_h101.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_codegree_correction.py` (-ISB, -ISBO): `1628 exhaustive graph-and-weight cases passed; dropped triple correction detected.`
- `verify_h101.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552276](https://doi.org/10.5281/zenodo.25552276) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25460610](https://doi.org/10.5281/zenodo.25460610) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25431666](https://doi.org/10.5281/zenodo.25431666) |

## Cite

```bibtex
@misc{jung25431665,
  author = {Jung, Henry Chan},
  title = {An O(|V|) Collapse Law for Unbalanced Blow-Ups of C4-Free Graphs: Exact f-Vector, Generating Function, Defect, Sharpness, Zero-Defect Criterion, and Codegree Correction},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25552276}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
