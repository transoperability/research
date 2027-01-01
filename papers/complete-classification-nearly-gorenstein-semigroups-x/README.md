# Nearly Gorenstein four-generator semigroups and canonical trace obstructions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25858598](https://doi.org/10.5281/zenodo.25858598) · [All versions: 10.5281/zenodo.25467718](https://doi.org/10.5281/zenodo.25467718) · [Zenodo record](https://zenodo.org/records/25858598)

**Keywords:** numerical semigroup, nearly Gorenstein, canonical trace, pseudo-Frobenius set, Cohen-Macaulay type, symmetry defect, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

For integers p ≥ 4 and d ≥ 2, let S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ with x = pd + 2. A numerical semigroup S with maximal ideal 𝔪 = S {0} is nearly Gorenstein if 𝔪 ⊆ tr (S), where tr (S) = K(S) + (S − K(S)) is the trace of its canonical ideal K(S) = ⋃_(f ∈ PF (S))(F(S) − f + S). We prove unconditionally that sufficiency holds for d = 2 and every p ≥ 4 (where the generators form an arithmetic progression, so the arithmetic-sequence theorem of Herzog, Hibi, and Stamate applies directly, realizing Cohen–Macaulay types t ∈ {1, 2, 3} for all p ≥ 4 by Proposition). For odd d ≥ 3 with p ≡ 3 (mod d + 1) (the symmetric locus, t = 1), we also prove unconditionally that S(p, d) is symmetric—hence nearly Gorenstein—for all such (p, d), by exhibiting an explicit layering over ⟨a, a + 1⟩ (q = d + 1, a = (x − d)/q) with Frobenius number F(S)=q(a^2-a-1+ q2(a+1))-q+1. Necessity—that every non-symmetric pair with d ≥ 3 fails 𝔪 ⊆ tr (S)—is verified exhaustively by exact pure-integer computation across 2 ≤ d ≤ 30, 4 ≤ p ≤ 60 (1,653 pairs in total; 738 non-symmetric odd-d and 798 even-d pairs) and conjectured for all (p, d) beyond. Across this verified grid, the Cohen–Macaulay type formula, the collapse of almost symmetry to symmetry, and the failing generator pattern G ∩ tr (S) depend solely on d and r = (p − 3) mod (d + 1), splitting into seven exact obstruction classes. We also record the observed shift structure of F(S) − PF (S), including exact separation laws δ(p, d) = d − 1 for odd d ≥ 3, r ∈ {1, 2} and even d ≥ 4, r ∈ {2, 3}, and δ(p, d) = x − (d − 1) for even d ≥ 4, r = 1. All computations are verified by a pure-integer standard-library script with zero floating-point arithmetic, zero division/modulo operators, an independent K + (S − K) cross-check, fail-closed CLI validation, and dual-mode reproducibility.

Open question. The x = pd + c slice. When x = pd + 2 is replaced by x = pd + c (c ≥ 3), a computation for 3 ≤ c ≤ 8, 2 ≤ d ≤ 10, 4 ≤ p ≤ 60 (Gate 11) finds that d = 2 is nearly Gorenstein for every p (arithmetic progression) and that even d with 4 ≤ d ≤ 10 is never nearly Gorenstein. The latter does not persist for all even d: (c, d, p) = (4, 14, 4) gives S = ⟨46, 59, 60, 61⟩ with PF (S) = {491}, so S is symmetric. For odd d ≥ 3, every p ≡ c + 1 (mod d + 1) with p ≥ 4 gives a symmetric semigroup by the same …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_complete-classification-nearly-gorenstein-semigroups-x.pdf](Jung_2026_complete-classification-nearly-gorenstein-semigroups-x.pdf) | 160,269 | `f0e30af1cbd17e5cbbf4119ccbb93175f739a7609d4ffc36ed9c38ccdb1481cf` | [Zenodo](https://zenodo.org/records/25858598/files/Jung_2026_complete-classification-nearly-gorenstein-semigroups-x.pdf?download=1) |
| complete-classification-nearly-gorenstein-semigroups-x-reproduction-1.0.7.zip | 172,294 | `841d3449e727a2e41ac380e173ba37e48d01c86085ae845bc438f2725ce80210` | [Zenodo](https://zenodo.org/records/25858598/files/complete-classification-nearly-gorenstein-semigroups-x-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq62.py` (-ISB, -ISBO): `SUMMARY: 11/11 PASS (neg=False)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2027-01-01 | [10.5281/zenodo.25858598](https://doi.org/10.5281/zenodo.25858598) |
| 1.0.6 | 2027-01-01 | [10.5281/zenodo.25855074](https://doi.org/10.5281/zenodo.25855074) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25732523](https://doi.org/10.5281/zenodo.25732523) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25728976](https://doi.org/10.5281/zenodo.25728976) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25721740](https://doi.org/10.5281/zenodo.25721740) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25656132](https://doi.org/10.5281/zenodo.25656132) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25499141](https://doi.org/10.5281/zenodo.25499141) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467719](https://doi.org/10.5281/zenodo.25467719) |

## Cite

```bibtex
@misc{jung25467718,
  author = {Jung, Henry Chan},
  title = {Nearly Gorenstein four-generator semigroups and canonical trace obstructions},
  year = {2027},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858598}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
