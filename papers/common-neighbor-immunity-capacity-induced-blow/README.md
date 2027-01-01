# Common-Neighbor Immunity and Capacity-Induced Blow-Up in Multi-Bridge Non-Clique Pure-Module Peeling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25489096](https://doi.org/10.5281/zenodo.25489096) · [All versions: 10.5281/zenodo.25398575](https://doi.org/10.5281/zenodo.25398575) · [Zenodo record](https://zenodo.org/records/25489096)

**Keywords:** coalition games, average-degree-equalized payoff, pure module peeling, multi-bridge capacity, common-neighbor immunity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. Suppose a non-clique pure module M of size t is attached to a core C (|V| = N) by k = ∑_(u ∈ M)b^(ext)(u) external bridges where each vertex u ∈ M may carry up to c ≥ 1 bridges (0 ≤ b^(ext)(u) ≤ c). For an unattached-vertex veto threshold b^(*) ≥ 2, define the shield number σ(M, b^(*)):= max {|M N_(M)[U]|} over all nonempty proper subsets U ⊊ V(M) whose boundary B(U) = N_(M)(U) satisfies |N_(M)(y) ∩ B(U)| ≤ b^(*) − 1 for every y ∈ U. For all sufficiently large c (and every c ≥ b^(*) − 1 when the maximizing set is fixed), the exact unattached-veto threshold obeys the linear law k_(unatt)(M, b^(*), c) + 1 = σ(M, b^(*)) c + κ₀(M, b^(*)) + 1, where κ₀(M, b^(*)):= β(U^(*), b^(*)) is the optimal boundary weight at a b^(*)-valid subset U^(*) maximizing |F(U)|c + β(U, b^(*)). Thus the threshold stays completely frozen at its unit-bridge value for all c ≥ 1 if and only if σ(M, b^(*)) = 0, and blows up linearly as Θ(c) otherwise. A sufficient condition for immunity (tight at the octahedron b^(*) = λ_(non) + 1) is the common-neighbor bound λ_(non)(M):= min_(u ≠ v, uv ∉ E(M))|N_(M)(u) ∩ N_(M)(v)| ≥ b^(*). On the octahedron K_(2, 2, 2) (λ_(non) = 4), the threshold stays frozen at 4 for b^(*) = 3 (and at 5 for b^(*) = 4) across all c ≥ 1, then flips to linear blow-up (8, 9, 10 at c = 3, 4, 5; equivalently 9, 10, 11 at c = 4, 5, 6; σ = 1) at b^(*) = 5. Method. We decompose the attachment support into shielded vertices F(U) = M N_(M)[U] (unconstrained up to capacity c) and boundary vertices B(U) (capped by b^(*) − 1), combined with a one-line common-neighbor obstruction. Verification. Pure Python standard-library verification (fractions.Fraction, itertools, zero floats) confirms 117 structural, linear-tail, and phase-flip checks across six non-clique topologies (P₄, C₅, C₆, K_(3, 3), K_(2, 2, 2), K₅ − e), 225 exhaustive k = 4 bridge vectors on K_(2, 2, 2) (c = 1, 2, 3), 7 exact single-vertex multi-bridge checks on P₇ + K_(2, 2, 2), and 2 negative controls with zero dual-mode (-I -S -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_common-neighbor-immunity-capacity-induced-blow.pdf](Jung_2026_common-neighbor-immunity-capacity-induced-blow.pdf) | 80,613 | `8111cc06bad5306a14e3732e3a52e069bf62bd204f47bde009200fa634100e38` | [Zenodo](https://zenodo.org/records/25489096/files/Jung_2026_common-neighbor-immunity-capacity-induced-blow.pdf?download=1) |
| common-neighbor-immunity-capacity-induced-blow-reproduction-1.0.1.zip | 88,796 | `ba26279ca7e4d7ce5eb60e88f813067d1679fec8862a3e1ea96db30126bba42f` | [Zenodo](https://zenodo.org/records/25489096/files/common-neighbor-immunity-capacity-induced-blow-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multibridge_peeling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multibridge_peeling.py` (-ISB, -ISBO): `MULTIBRIDGE_CHECKS=117 EXHAUSTIVE_K4_VECS=225 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489096](https://doi.org/10.5281/zenodo.25489096) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398576](https://doi.org/10.5281/zenodo.25398576) |

## Cite

```bibtex
@misc{jung25398575,
  author = {Jung, Henry Chan},
  title = {Common-Neighbor Immunity and Capacity-Induced Blow-Up in Multi-Bridge Non-Clique Pure-Module Peeling},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25489096}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
