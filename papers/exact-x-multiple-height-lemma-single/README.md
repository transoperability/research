# Exact x-Multiple Height Lemma and Single-Branch Closed-Form Frobenius Number for a Four-Generator Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25467656](https://doi.org/10.5281/zenodo.25467656) · [All versions: 10.5281/zenodo.25467655](https://doi.org/10.5281/zenodo.25467655) · [Zenodo record](https://zenodo.org/records/25467656)

**Keywords:** numerical semigroups, Frobenius number, Apery sets, closed-form formula, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery sets

## Abstract

We eliminate the remaining search in the Frobenius problem for the four-generator numerical semigroup S = ⟨x, g₁, g₂, h⟩ with x = pd + 2, a = g₁ = x − d, b = g₂ = x − 1, and h = x + 1 across the entire domain p ≥ 4 and d ≥ 2. Starting from the three-candidate global residue decoder A(t), we uncover an exact algebraic identity: in every column k = p − s (1 ≤ s ≤ p), both upper-envelope height differences U_(k, wrap) − L_(k) = (s(d + 1) − p + 3)x and U_(k, next) − L_(k) = (d + 1)x are exact integer multiples of x with zero remainder. Consequently, every tent intersection is either an integer or a half-integer, and every odd height multiple leaves a constant margin of exactly 1 between adjacent lattice points. This yields a strict, elementary, ten-line proof that the global Frobenius number is given unconditionally by a single-branch closed-form formula comparing at most two adjacent columns s_(sat) = 1 + ⌈(p − 3)/(d + 1)⌉ and s_(sat) − 1, with zero casework on parity or small-d versus large-d regimes. All identities and bounds are verified by a standalone pure-integer Python script across p ∈ {4, …, 40} and all benchmarks in Table 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-x-multiple-height-lemma-single-reproduction-1.0.0.zip |  | `7eb73d29c7275800c4ac378b38c31627a62a4d580227a5217bee36c159fa5857` | [Zenodo](https://zenodo.org/records/25467656/files/exact-x-multiple-height-lemma-single-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-x-multiple-height-lemma-single.pdf |  | `0ee905f1fe663ec5733a59d18cc282428e86b45a7c0ae21a8577cf84a940a508` | [Zenodo](https://zenodo.org/records/25467656/files/Jung_2026_exact-x-multiple-height-lemma-single.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq57.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467656](https://doi.org/10.5281/zenodo.25467656) |

## Cite

```bibtex
@misc{jung25467655,
  author = {Jung, Henry Chan},
  title = {Exact x-Multiple Height Lemma and Single-Branch Closed-Form Frobenius Number for a Four-Generator Family},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467656}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
