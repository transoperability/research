# Normalized Apery Quotient Lemma and O(1) Closed-Form Genus for a Four-Generator Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25467664](https://doi.org/10.5281/zenodo.25467664) · [All versions: 10.5281/zenodo.25467663](https://doi.org/10.5281/zenodo.25467663) · [Zenodo record](https://zenodo.org/records/25467664)

**Keywords:** numerical semigroups, genus, Apery sets, symmetry defect, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery sets

## Abstract

We derive an exact O(1) closed-form formula for the genus g(S) = |ℤ_(≥ 0) S| of the four-generator numerical semigroup S = ⟨x, g₁, g₂, h⟩ with x = pd + 2, a = g₁ = x − d, b = g₂ = x − 1, and h = x + 1 across the entire domain p ≥ 4 and d ≥ 2. Building on the exact x-multiple height lemma, we prove the normalized Apéry quotient identity A(kd + j) = (k + min (j, M_(s) − j))x − (kd + j), which collapses Selmer’s genus formula into a pure sum of triangular numbers over three zones: an unsaturated left ramp (1 ≤ s ≤ L:= s_(sat) − 2), a single transition column (s_(prev) = s_(sat) − 1), and a saturated right plateau (s_(sat) ≤ s ≤ p). Two unexpected algebraic cancellations make the formula remarkably compact: in every unsaturated left column, the parameter p cancels identically, leaving d²s + 3d − C(d, 2); and the rightmost boundary excess at s = 1 (from J₁ = d + 1 instead of d − 1) equals the universal constant 5 for every (p, d) with L ≥ 1. Combining g(S) with the closed-form Frobenius number F(S) yields the exact symmetry defect 2g(S) − F(S) − 1 in O(1) arithmetic operations and identifies the symmetric subfamily d = 2, p = 3m + 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| normalized-apery-quotient-lemma-o-1-reproduction-1.0.0.zip |  | `254139ccb8ac00ce63af2fefb174befab43a05d44df63bd88c9da43129ac92c8` | [Zenodo](https://zenodo.org/records/25467664/files/normalized-apery-quotient-lemma-o-1-reproduction-1.0.0.zip?download=1) |
| Jung_2026_normalized-apery-quotient-lemma-o-1.pdf |  | `97d7217471a8f91206a46699965025abc662098d15b198e133d8dccc38595886` | [Zenodo](https://zenodo.org/records/25467664/files/Jung_2026_normalized-apery-quotient-lemma-o-1.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq58.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467664](https://doi.org/10.5281/zenodo.25467664) |

## Cite

```bibtex
@misc{jung25467663,
  author = {Jung, Henry Chan},
  title = {Normalized Apery Quotient Lemma and O(1) Closed-Form Genus for a Four-Generator Family},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467664}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
