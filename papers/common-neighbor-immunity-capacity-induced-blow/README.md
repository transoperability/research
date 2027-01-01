# Common-Neighbor Immunity and Capacity-Induced Blow-Up in Multi-Bridge Non-Clique Pure-Module Peeling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25818111](https://doi.org/10.5281/zenodo.25818111) · [All versions: 10.5281/zenodo.25398575](https://doi.org/10.5281/zenodo.25398575) · [Zenodo record](https://zenodo.org/records/25818111)

**Keywords:** coalition games, average-degree-equalized payoff, pure module peeling, multi-bridge capacity, common-neighbor immunity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. Suppose a non-clique pure module M of size t is attached to a core C inside a host graph with vertex set V = V(C) ∪ V(M), |V| = N by k = ∑_(u ∈ M)b^(ext)(u) external bridges where each vertex u ∈ M may carry up to c ≥ 1 bridges (0 ≤ b^(ext)(u) ≤ c ≤ N − t for bridges to distinct core vertices; the capacity law itself is stated for the abstract capacity c). For an unattached-vertex veto threshold b^(*) ≥ 2, define the shield number σ(M, b^(*)):= max {|M N_(M)[U]|} over all nonempty proper subsets U ⊊ V(M) whose boundary B(U) = N_(M)(U) satisfies |N_(M)(y) ∩ B(U)| ≤ b^(*) − 1 for every y ∈ U. For every c ≥ b^(*) − 1, k_(unatt)(M, b^(*), c) = max_(U b^(*)-valid)(|F(U)|c + β(U, b^(*))); defining the c-independent intercept κ₀(M, b^(*)):= max {β(U, b^(*)): U b^(*)-valid, |F(U)| = σ(M, b^(*))} and the onset c₀:= max {b^(*) − 1, max_(U b^(*)-valid, |F(U)| < σ)⌈(β(U, b^(*)) − κ₀)/(σ − |F(U)|)⌉} (exact when c₀ > b^(*) − 1), for every c ≥ c₀ the exact unattached-veto threshold obeys the linear law k_(unatt)(M, b^(*), c) + 1 = σ(M, b^(*)) c + κ₀(M, b^(*)) + 1. Thus the threshold is constant for all c ≥ b^(*) − 1 if and only if σ(M, b^(*)) = 0 (it may still rise between c = 1 and c = b^(*) − 1 when σ = 0, as shown by an explicit 7-vertex graph G₇ at b^(*) = 3 rising from 5 to 6 and an 8-vertex graph G₈ rising from 4 to 5), and blows up linearly as Θ(c) otherwise. A sufficient condition for immunity (tight for every λ ≥ 2 via K_(λ, λ) at b^(*) = λ_(non) + 1) is the common-neighbor bound λ_(non)(M):= min_(u ≠ v, uv ∉ E(M))|N_(M)(u) ∩ N_(M)(v)| ≥ b^(*). On the octahedron K_(2, 2, 2) (λ_(non) = 4), the threshold stays frozen at 4 for b^(*) = 3 (and at 5 for b^(*) = 4) across all c ≥ 1, then flips to linear blow-up (8, 9, 10 at c = 3, 4, 5; equivalently 9, 10, 11 at c = 4, 5, 6; σ = 1) at b^(*) = 5. Method. We decompose the attachment support into shielded vertices F(U) = M N_(M)[U] (unconstrained up to capacity c) and boundary vertices B(U) (capped by min (c, b^(*) − 1)), combined with a one-line common-neighbor obstruction. Verification. Pure Python standard-library verification (fractions.Fraction, itertools, sys; zero floats) explicitly asserts all six table rows (P₄, C₅, C₆, K_(3, 3), K_(2, 2, 2), K₅ − e), their exact c₀ onsets, the K_(2, 2, 2) phase-flip thresholds, the 7-vertex σ = 0 counterexample G₇ (5 → 6 at b^(*) = 3), the 8-vertex σ = 0 counterexample G₈ (4 → 5 at b^(*) = 3), the 8-vertex b^(*) = 4 vertex-minimal counterexample H₈ (6 → 7 at c = 1 → 2), exhaustive n ≤ 6 connected non-clique minimality verification at b^(*) = 3 (zero rises), 225 exhaustive k = 4 bridge vectors on K_(2, 2, 2) (c = 1, 2, 3), 7 exact single-vertex multi-bridge checks for P₇ + K_(2, 2, 2), and two failure-injection negative controls (--negative 1, --negative 2, exit 1) with identical dual-mode (-I -S -B vs. -I -B -O) output.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_common-neighbor-immunity-capacity-induced-blow.pdf |  | `7162dc8819cf1b14e8b56f1e40570816856c6c211eed4c9dab65a966df4d9474` | [Zenodo](https://zenodo.org/records/25818111/files/Jung_2026_common-neighbor-immunity-capacity-induced-blow.pdf?download=1) |
| common-neighbor-immunity-capacity-induced-blow-reproduction-1.0.8.zip |  | `ab15c821fd889fd5ef4b0dd830e5c4e10017a648161a36533b423de46d617d97` | [Zenodo](https://zenodo.org/records/25818111/files/common-neighbor-immunity-capacity-induced-blow-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multibridge_peeling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multibridge_peeling.py` (-ISB, -ISBO): `MULTIBRIDGE_CHECKS=134 EXHAUSTIVE_K4_VECS=225 G7_COUNTEREX=PASS G8_COUNTEREX=PASS H8_COUNTEREX=PASS STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-31 | [10.5281/zenodo.25818111](https://doi.org/10.5281/zenodo.25818111) |
| 1.0.7 | 2026-12-31 | [10.5281/zenodo.25803118](https://doi.org/10.5281/zenodo.25803118) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25797115](https://doi.org/10.5281/zenodo.25797115) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25791363](https://doi.org/10.5281/zenodo.25791363) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25784492](https://doi.org/10.5281/zenodo.25784492) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25777243](https://doi.org/10.5281/zenodo.25777243) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25773697](https://doi.org/10.5281/zenodo.25773697) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489096](https://doi.org/10.5281/zenodo.25489096) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398576](https://doi.org/10.5281/zenodo.25398576) |

## Cite

```bibtex
@misc{jung25398575,
  author = {Jung, Henry Chan},
  title = {Common-Neighbor Immunity and Capacity-Induced Blow-Up in Multi-Bridge Non-Clique Pure-Module Peeling},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818111}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
