# Universal Strictly Linear Weight-Height Bound on the Multi-Positive Lorentz Cut-Cone Boundary via Coprime-Tail Stars

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25467183](https://doi.org/10.5281/zenodo.25467183) · [All versions: 10.5281/zenodo.25467182](https://doi.org/10.5281/zenodo.25467182) · [Zenodo record](https://zenodo.org/records/25467183)

**Keywords:** Lorentz cut cone, open realizability, block-symmetric matrices, weight height, linear upper bound, coprime-tail star, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a multi-positive (r, s)-block partition (p; q) ∈ ℤ_(≥ 2)^(r + s) (r, s ≥ 2) on the Lorentz cut-cone boundary, let P:= ∑_i=1^r p_i, Q:= ∑_j=1^s q_j, and let H^(*)(p; q) denote the minimal integer weight height admitting a full-rank (open) cut-orbit realization. Prior minimal-step Two-Star bounds established H^(*)(p; q) ≤ Q − 4 in the light-tail regime P₁:= P − p_(r) > q_(s) (P₁ ≥ 4), but left a quadratic barrier H^(*)(p; q) ≤ Q²/8 + Q in the heavy-tail regime P₁ ≤ q_(s), prompting Open Question 1 of: does a strictly linear bound H^(*)(p; q) ≤ cmax (P, Q) hold universally for a constant c? We resolve this question affirmatively with the sharp constant c = 1 (): across every multi-positive signature (r, s) with r, s ≥ 2 and all block sizes p_(i), q_(j) ≥ 2, H^(*)(p; q) = 1 (P = Q), H^(*)(p; q) ≤ max (P, Q) − 2 (P ≠ Q). The proof introduces the Coprime-Tail Star construction for the heavy-tail regime P₁ ≤ q_(s) (): a five-line coprime residue reduction () produces coprime weights c, b_(s) ∈ {1, …, p_(r)} and a_(r) ≤ Q − P₁ ≤ Q − 2 whose (r + s) × (r + s) cut-orbit image matrix is block-lower-triangular with an explicit strictly positive closed-form product determinant whenever c < q_(s), complemented by a closed-form Boundary Split at the unique diagonal exception c = q_(s) (r = 2, p = (d, d), q_(s) = d, d ∤ Q₁). Together with the small-anchor completion at (q_(s), P₁) = (2, 3) () and the extremal lower bound H^(*)(d, d; d + 1, d) = d = (Q − 1)/2 of, this establishes that the worst-case weight height is strictly linear in max (P, Q) and pins the optimal universal constant c^(*) inside [(1)/(2), 1] (Proposition). All closed-form determinants and orbit witnesses are independently audited across 1,875 exact rational certificates by a pure-rational standard-library verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-strictly-linear-weight-height-bound-reproduction-1.0.0.zip |  | `bca0963ca817b6a65d8c17249e1b9905d6a6e21b0684ba450756742739eb6ce1` | [Zenodo](https://zenodo.org/records/25467183/files/universal-strictly-linear-weight-height-bound-reproduction-1.0.0.zip?download=1) |
| Jung_2026_universal-strictly-linear-weight-height-bound.pdf |  | `19faea0e833b88064cf4623e7e0b484ef6c715819a16bdeffb63a183beefb2dc` | [Zenodo](https://zenodo.org/records/25467183/files/Jung_2026_universal-strictly-linear-weight-height-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_linear_height.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_linear_height.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467183](https://doi.org/10.5281/zenodo.25467183) |

## Cite

```bibtex
@misc{jung25467182,
  author = {Jung, Henry Chan},
  title = {Universal Strictly Linear Weight-Height Bound on the Multi-Positive Lorentz Cut-Cone Boundary via Coprime-Tail Stars},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467183}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
