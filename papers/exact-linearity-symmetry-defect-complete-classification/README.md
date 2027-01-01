# Exact Linearity of the Symmetry Defect and Complete Classification of Symmetric Pairs for a Four-Generator Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25736592](https://doi.org/10.5281/zenodo.25736592) · [All versions: 10.5281/zenodo.25467672](https://doi.org/10.5281/zenodo.25467672) · [Zenodo record](https://zenodo.org/records/25736592)

**Keywords:** numerical semigroup, symmetry defect, pseudo-symmetric semigroup, Frobenius number, genus, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Using the single-branch closed-form Frobenius number F(S) and the O(1) closed-form genus g(S) for S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ (x = pd + 2, p ≥ 4, d ≥ 2), we prove that along each residue class p − 3 = m(d + 1) + r (0 ≤ r ≤ d), the symmetry defect sd (S) = 2g(S) − F(S) − 1 is an exact affine-linear function α(d, r) m + β(d, r) with explicit closed-form slope α(d, r) ≥ 0. From the exact zero-slope locus of α(d, r) and exact base-case evaluation at m₀ = 1_(r = 0), we obtain a complete if-and-only-if classification of all symmetric pairs: S(p, d) is symmetric precisely when d = 2 and p ≡ 1 (mod 3), or when d ≥ 3 is odd and p ≡ 3 (mod d + 1). In particular, no even d ≥ 4 is ever symmetric. Moreover, we prove that sd (S) ∉ {1, 2} for every (p, d), so the family contains no pseudo-symmetric semigroups and every non-symmetric pair satisfies sd (S) ≥ 3. All claims are cross-checked by a pure-integer standard-library script (linearity for d ≤ 24; classification for p ≤ 60, d ≤ 30; zero-slope locus for d ≤ 40; closed-form β(d, r) and sd = 3 uniqueness for d ≤ 60) against the global residue decoder on p ≤ 14, d ≤ 10. Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroup, symmetry defect, pseudo-symmetric semigroup, Frobenius number, genus.

Open question. Multiplicity of symmetry-defect values. Corollaries (in the paper) and (in the paper) close the explicit formula for β(d, r) and show that sd (S) = 3 has exact multiplicity 2. What is a closed form for the multiplicity #{(p, d): sd (S(p, d)) = k} for general k ≥ 4?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-linearity-symmetry-defect-complete-classification-reproduction-1.0.3.zip |  | `60461568249943c790a463a1e5220246791015c68a39750fc4600fd127a13ea3` | [Zenodo](https://zenodo.org/records/25736592/files/exact-linearity-symmetry-defect-complete-classification-reproduction-1.0.3.zip?download=1) |
| Jung_2026_exact-linearity-symmetry-defect-complete-classification.pdf |  | `0512bec038bc9bb6f279ec742b622abef2f41129be68f1e16c32dcfe67008c1a` | [Zenodo](https://zenodo.org/records/25736592/files/Jung_2026_exact-linearity-symmetry-defect-complete-classification.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_symmetry_defect.py` (-ISB, -ISBO): `SUMMARY: 9/9 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25736592](https://doi.org/10.5281/zenodo.25736592) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678536](https://doi.org/10.5281/zenodo.25678536) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489243](https://doi.org/10.5281/zenodo.25489243) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467673](https://doi.org/10.5281/zenodo.25467673) |

## Cite

```bibtex
@misc{jung25467672,
  author = {Jung, Henry Chan},
  title = {Exact Linearity of the Symmetry Defect and Complete Classification of Symmetric Pairs for a Four-Generator Family},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25736592}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
