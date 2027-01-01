# Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25628659](https://doi.org/10.5281/zenodo.25628659) · [All versions: 10.5281/zenodo.25615336](https://doi.org/10.5281/zenodo.25615336) · [Zenodo record](https://zenodo.org/records/25628659)

**Keywords:** coloring channels, independence polynomial, Lambert W, bipartite cut deletion, balanced bipartite block covering, B2AGI, Transoperability, Theory of Transoperability, ToT, Lambert $W$

## Abstract

A family ℱ ⊆ C([q], k) of t coloring channels over an alphabet [q] induces a pairs graph G(ℱ) whose capacity factor is Θ(ℱ) = 1/r_(G(ℱ)), where r_(G) is the smallest positive real root of the independence polynomial μ_(G)(z). Yu, Ge, and Schwartz settled both the dense incomplete pairwise balanced design (IPBD) regime q = (√(t)) (Theorem 10, matching Gubarev’s quasi-clique bound of Theorem 7) and the sparse sunflower regime q ≥ 1 + (k − 1)t for large t, leaving open the intermediate regime √(t) = o(q) and q = o(t) with fixed k ≥ 3. We determine the asymptotic growth rate of the maximum capacity factor Θ(q, k, t) in this intermediate regime down to the O(1) constant ln ⌊k²/4⌋ inside the Lambert-W denominator; the exact characterization of optimal families asked for in remains open. First, a bipartite cut-deletion upper bound separates high-degree core vertices U from low-degree residual vertices W and shows that each k-channel contributes at most ⌊k²/4⌋ crossing edges, yielding Θ(q, k, t) ≤ q/(W(q²/(⌊k²/4⌋t)) − o(1)). Second, a balanced bipartite block covering (BBBC) with core blocks of size c^(*) = ⌊k/2⌋ and residual blocks of size b^(*) = ⌈k/2⌉ embeds K_(r, q − r) ⊆ G(ℱ_(BBBC)) with r = ⌊k²/4⌋(t/q)(1 + o(1)), matching the upper bound up to o(1) in the denominator. This establishes the strict three-way effective-core hierarchy k − 1 < ⌊k²/4⌋ < C(k, 2) (left strict for k ≥ 4, right strict for k ≥ 3). Third, zero-float integer fixed-point certificates verify finite separations on six parameter tuples with q ∈ {10⁶, 10⁷, 10⁸} and k ∈ {4, 6} between the complete-bipartite core-one proxy Θ(K_(r_(core1), q − r_(core1))), the BBBC lower bound, the cut-deletion upper threshold, and the Gubarev bound value, and certify the exact bracket 13 < Θ(ℱ_(BBBC)) < 14 on the protein-identification alphabet q = 20 with k = 5, t = 12, where an explicit core-one family has 12 < Θ < 13. The finite certificates are checked by a pure-Python verifier and an ISO C99 verifier with matching FNV-1a checksum; a zero-import Lean 4 file formalizes the cut inequality, the constant hierarchy, and the q = 20 polynomial inequalities, but not the Suite A certificates or the asymptotics.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_coloring-channels-cut-capacity.pdf](Jung_2026_coloring-channels-cut-capacity.pdf) | 136,480 | `84a936888dfeb535ee240689694c617c27a7dd02eb9afea10c1c291e4c896de8` | [Zenodo](https://zenodo.org/records/25628659/files/Jung_2026_coloring-channels-cut-capacity.pdf?download=1) |
| coloring-channels-cut-capacity-reproduction-1.0.1.zip | 164,557 | `59c081df97c549af53cb5b90e2ef220bb96f4eaa2a0373a323cdbd62d62a895c` | [Zenodo](https://zenodo.org/records/25628659/files/coloring-channels-cut-capacity-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`: `'YuGeSchwartz261229650ColoringChannels.thm12_protein_q20_k5_t12_separation' does not depend on any axioms`
- `verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c` (-O0, -O3): `TOTAL_FNV1A_64=2914d029e448abea`
- `ip.py` (-ISB, -ISBO): `formula mismatches: 0 | qcap K_{r,q-r} q=20: [9.109589, 10.858942, 12.041142, 12.918103, 13.586983, 14.095779, 14.471584`
- `verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=2914d029e448abea`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628659](https://doi.org/10.5281/zenodo.25628659) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615337](https://doi.org/10.5281/zenodo.25615337) |

## Cite

```bibtex
@misc{jung25615336,
  author = {Jung, Henry Chan},
  title = {Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628659}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
