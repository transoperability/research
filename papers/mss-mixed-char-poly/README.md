# On the Marcus–Spielman–Srivastava Mixed-Characteristic Conjecture: A Proof in Dimension 2 and Exact Counterexamples Beyond Xu–Xu

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25646776](https://doi.org/10.5281/zenodo.25646776) · [All versions: 10.5281/zenodo.25622440](https://doi.org/10.5281/zenodo.25622440) · [Zenodo record](https://zenodo.org/records/25646776)

**Keywords:** mixed characteristic polynomial, Marcus-Spielman-Srivastava conjecture, Laguerre polynomials, interlacing families, exact rational certificate, counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Marcus, Spielman, and Srivastava (Ann. of Math. 182, 2015, §7.2) asked whether, over finite families of d × d positive semidefinite (PSD) Hermitian matrices with ∑_(i)A_(i) = I_(d) and Tr (A_(i)) ≤ ε, the largest root λ_(max)(μ[A₁, …, A_(m)]) of the mixed characteristic polynomial is maximized when as many matrices as possible equal (ε/d)I_(d). Xu and Xu (arXiv:2612.40299v1, 2026) stated this as Conjecture 1 and disproved it at ε_(k) = 2/(2k + 1) for sufficiently large odd d, leaving other fixed ε and small dimensions open. We establish two main results and carry forward one explicit correction issued in Version 1.0.1. In dimension d = 2 (), the conjecture holds for every ε > 0 and every finite PSD Hermitian family, including non-commuting complex families, with the scalar family P_(2, ε) as the unique maximizer up to permutation and zero matrices (elementary proof, spot-checked from the definition on 120 non-commuting families). In finite dimensions d ≥ 15 (), exact rational certificates verify 11 new rational forward counterexamples and reproduce Xu and Xu’s case d = 61, ε = 2/3 exactly—with d = 15, ε = 7/2 being the smallest dimension for which we exhibit a block-scalar-split counterexample, not a minimality proof over all families in 𝒜(d, ε) or over all block-scalar splits—together with 4 irrational values of ε (via, here proved for N = ⌊d/ε⌋ ≥ 1 with the N = 0 counterexample noted) and 1 reverse case (d = 59, ε = 2/3, not a counterexample), showing a sign flip at ε = 2/3 between d = 59 and d = 61. In, we formally retract the asymptotic gap formula (Theorem 4) of Version 1.0.0, which contradicted Xu and Xu’s Eq. (13) and rested on a degree-mismatched Laguerre expression, and replace it with the exact degree-d Laguerre representation derived from Xu and Xu’s Eq. (5).

Open question. Conjecture 1 holds in dimension d = 2 for every ε > 0 and every finite PSD Hermitian family, uniquely maximized by P_(2, ε) up to permutation and zero matrices (Theorem (in the paper)). For d ≥ 15, exact rational certificates verify 11 new rational forward counterexamples, Xu–Xu’s d = 61, ε = 2/3 benchmark, and 4 irrational values of ε (Table (in the paper)), while d = 59, ε = 2/3 is a reverse case.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mss-mixed-char-poly.pdf |  | `c4d9c1348e200cc03f8e475cc7a839c27a850f3f64277241c4587b4d94e3cbc1` | [Zenodo](https://zenodo.org/records/25646776/files/Jung_2026_mss-mixed-char-poly.pdf?download=1) |
| mss-mixed-char-poly-reproduction-1.0.2.zip |  | `36cdd88d02264d924dc7d7608879b9ad146ffbc4a7aa6d0dd73eb25bad9d83c2` | [Zenodo](https://zenodo.org/records/25646776/files/mss-mixed-char-poly-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `mss_mixed_char_poly_lean4.lean`: `'XuXu261240299.unit_fraction_exceptional_set_zero_remainder' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_xu_xu_2612_40299_c99.c` (-O0, -O3): `SUMMARY: passed=60 failed=0 FNV1A_64=769abb2b74002f2d`
- `check_independent_mss.py` (-ISB, -ISBO): `SUMMARY all_pass=True mutations_caught=7/7`
- `verify_xu_xu_2612_40299.py` (-ISB, -ISBO): `SUMMARY: passed=60 failed=0 FNV1A_64=769abb2b74002f2d`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25646776](https://doi.org/10.5281/zenodo.25646776) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25634577](https://doi.org/10.5281/zenodo.25634577) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622441](https://doi.org/10.5281/zenodo.25622441) |

## Cite

```bibtex
@misc{jung25622440,
  author = {Jung, Henry Chan},
  title = {On the Marcus–Spielman–Srivastava Mixed-Characteristic Conjecture: A Proof in Dimension 2 and Exact Counterexamples Beyond Xu–Xu},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25646776}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
