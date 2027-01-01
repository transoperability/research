# Quadratic Pivot Sharpening and Exact Sign-Change Bounds for Planar Distance Labeling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25771071](https://doi.org/10.5281/zenodo.25771071) · [All versions: 10.5281/zenodo.25746742](https://doi.org/10.5281/zenodo.25746742) · [Zenodo record](https://zenodo.org/records/25771071)

**Keywords:** planar graphs, distance labeling, sign-change binary words, potential function, transfer matrix, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Alstrup and Jensen (arXiv:2612.41099v1) give a self-contained exact distance labeling scheme for unweighted undirected planar graphs using O(n^(1/3)log¹²(n + 2)) bits per vertex (Theorem 2.1), powered by a binary-word labeling theorem for 2-sign-change families (Theorem 2.3, O(√(d)log^11(d+2)) bits). All five theorems in this paper apply exclusively to that published self-contained proof in Sections 2 and 3; they make no claim against the authors’ announced ongoing O(n^(1/3)) scheme, construction time, or stretch-(1 + ε) scheme. First, complementing the upper bound already proved in Lemma 3.2 of, we give an elementary monic-polynomial bijection onto a sentinel-flip family proving N_r(d) = ∑_k=0^r+1C(d,k) exactly for all r, d ≥ 0. Second, replacing their one-sided median candidate window with a two-sided window and applying the sharp quadratic identity 2(x² + y²) ≤ (1 + 4ε²)a² cuts the r = 2 potential constant from C_(AJ) = 3h¹⁵ to C_sharp = (25)/(24)h^14, reducing Proposition 3.1 from log⁹ to log⁸ and Theorem 2.3 from log¹¹ to log¹⁰. Third, we extend the sharpened word-labeling theorem to all r ≥ 1 as a standalone combinatorial result (O_r(√(d)log^2r+6(d+2)) bits, unrelated to planar graphs for r ≠ 2). Fourth, arithmetically balancing the published Section 2.5 band-width expression lowers log¹² to log^(25/3) (with unmodified Theorem 2.3) and log^(23/3) (combined with our quadratic pivot sharpening), and is optimal up to constant factors within that displayed expression. Fifth, within the additive two-term potential class Φ₁ + Φ₂ only, a 2 × 2 transfer-matrix certificate requiring worst-case per-step growth λ_(max) ≤ 1 + 2/h forces u < 4/h, i.e., R > (h/4)^(2(r + 1)), for the unswapped rule (and u < 16/(3h), i.e., R > (3h/16)^(2(r + 1)), for an idealized swapped rule).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quadratic-pivot-sharpening-exact-sign-change-reproduction-1.0.2.zip |  | `ba496de19f5313492dda5bdce805eae36fc7676ffc9d11a276fdcd8f97986dda` | [Zenodo](https://zenodo.org/records/25771071/files/quadratic-pivot-sharpening-exact-sign-change-reproduction-1.0.2.zip?download=1) |
| Jung_2026_quadratic-pivot-sharpening-exact-sign-change.pdf |  | `9032944637fe36cb5878148de9d8d8fbff71fa0de001b2520727c304618ef2b7` | [Zenodo](https://zenodo.org/records/25771071/files/Jung_2026_quadratic-pivot-sharpening-exact-sign-change.pdf?download=1) |

## Machine check before release

- `verify_planar_sign_change.py` (-ISB, -ISBO): `ALL_5_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25771071](https://doi.org/10.5281/zenodo.25771071) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25756037](https://doi.org/10.5281/zenodo.25756037) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25746743](https://doi.org/10.5281/zenodo.25746743) |

## Cite

```bibtex
@misc{jung25746742,
  author = {Jung, Henry Chan},
  title = {Quadratic Pivot Sharpening and Exact Sign-Change Bounds for Planar Distance Labeling},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25771071}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
