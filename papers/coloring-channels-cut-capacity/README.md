# Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2027-01-02 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25872457](https://doi.org/10.5281/zenodo.25872457) · [All versions: 10.5281/zenodo.25615336](https://doi.org/10.5281/zenodo.25615336) · [Zenodo record](https://zenodo.org/records/25872457)

**Keywords:** coloring channels, independence polynomial, bipartite cut deletion, balanced bipartite block covering, Lambert W, B2AGI, Transoperability, Theory of Transoperability, ToT, Lambert $W$

## Abstract

A family ℱ ⊆ C([q], k) of t coloring channels over an alphabet [q] induces a pairs graph G(ℱ) whose capacity factor is Θ(ℱ) = 1/r_(G(ℱ)), where r_(G) is the smallest positive real root of the independence polynomial μ_(G)(z). Yu, Ge, and Schwartz settled the dense regime for the incomplete pairwise balanced design (IPBD) parameters with q = (√(t)) (Theorem 10, matching Gubarev’s quasi-clique bound of Theorem 7) and the sparse sunflower regime q ≥ 1 + (k − 1)t for large t, leaving open the intermediate regime √(t) = o(q) and q = o(t) with fixed k ≥ 3. We determine the asymptotic growth rate of the maximum capacity factor Θ(q, k, t) in this intermediate regime down to the O(1) constant ln ⌊k²/4⌋ inside the Lambert-W denominator; the exact characterization of optimal families asked for in remains open. First, a bipartite cut-deletion upper bound separates high-degree core vertices U from low-degree residual vertices W and shows that each k-channel contributes at most ⌊k²/4⌋ crossing edges, yielding Θ(q, k, t) ≤ q/(W(q²/(⌊k²/4⌋t)) − o(1)). Second, a balanced bipartite block covering (BBBC) with core blocks of size c^(*) = ⌊k/2⌋ and residual blocks of size b^(*) = ⌈k/2⌉ embeds K_(r, q − r) ⊆ G(ℱ_(BBBC)) with r = ⌊k²/4⌋(t/q)(1 + o(1)), matching the upper bound up to o(1) in the denominator. This establishes the three-way effective-core hierarchy k − 1 ≤ ⌊k²/4⌋ < C(k, 2) (left strict for k ≥ 4 with equality at k = 3, right strict for k ≥ 3). Third, zero-float integer fixed-point certificates verify finite separations on six parameter tuples with q ∈ {10⁶, 10⁷, 10⁸} and k ∈ {4, 6} between the complete-bipartite core-one proxy Θ(K_(r_(core1), q − r_(core1))), the BBBC lower bound, the cut-deletion upper threshold, and the Gubarev bound value, and certify the exact bracket 13 < Θ(ℱ_(BBBC)) < 14 on the protein-identification alphabet q = 20 with k = 5, t = 12, where an explicit core-one family has 12 < Θ < 13. The finite certificates are checked by a pure-Python verifier and an ISO C99 verifier with matching FNV-1a checksum; a zero-import Lean 4 file formalizes the cut inequality, the constant hierarchy, and the q = 20 polynomial inequalities, but not the Suite A certificates or the asymptotics.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_coloring-channels-cut-capacity.pdf](Jung_2026_coloring-channels-cut-capacity.pdf) | 148,991 | `b0ec1782ea0b632bf67a0418fbba8bad3840e5aea7fbe627b13ded79444fa47d` | [Zenodo](https://zenodo.org/records/25872457/files/Jung_2026_coloring-channels-cut-capacity.pdf?download=1) |
| coloring-channels-cut-capacity-reproduction-1.0.6.zip | 183,042 | `660339994ce0f2f0c533ce96f4a6e1acd2ca5a5700ff925ac9fde2c78e587672` | [Zenodo](https://zenodo.org/records/25872457/files/coloring-channels-cut-capacity-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`: `'YuGeSchwartz261229650ColoringChannels.thm12_protein_q20_k5_t12_separation' does not depend on any axioms`
- `verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c` (-O0, -O3): `TOTAL_FNV1A_64=9ade8f994151ab94`
- `ip.py` (-ISB, -ISBO): `formula mismatches: 0 | qcap K_{r,q-r} q=20: [9.109589, 10.858942, 12.041142, 12.918103, 13.586983, 14.095779, 14.471584`
- `verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=9ade8f994151ab94`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2027-01-02 | [10.5281/zenodo.25872457](https://doi.org/10.5281/zenodo.25872457) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25773911](https://doi.org/10.5281/zenodo.25773911) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25736085](https://doi.org/10.5281/zenodo.25736085) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25695632](https://doi.org/10.5281/zenodo.25695632) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25685981](https://doi.org/10.5281/zenodo.25685981) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628659](https://doi.org/10.5281/zenodo.25628659) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615337](https://doi.org/10.5281/zenodo.25615337) |

## Cite

```bibtex
@misc{jung25615336,
  author = {Jung, Henry Chan},
  title = {Bipartite Cut-Deletion Bounds, Balanced Block Coverings, and Asymptotic Capacity of Coloring Channel Sequences in the Intermediate Regime},
  year = {2027},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25872457}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
