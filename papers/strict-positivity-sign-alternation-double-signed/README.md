# Strict Positivity and Sign Alternation for Double-Signed Tripod Generating Functions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25876684](https://doi.org/10.5281/zenodo.25876684) · [All versions: 10.5281/zenodo.25872163](https://doi.org/10.5281/zenodo.25872163) · [Zenodo record](https://zenodo.org/records/25876684)

**Keywords:** q-series, tripod generating functions, Rogers-Fine identity, Heine transformation, overpartitions, B2AGI, Transoperability, Theory of Transoperability, ToT, $q$-series, Rogers--Fine identity

## Abstract

Andrews and El Bachraoui (arXiv:2612.50658v1) introduced signed tripod generating functions F_(a, b, c)(q), E_(a, b, c)(q), and W_(a, b, c)(q) (a, b, c ∈ {1, −1}) and posed three open conjectures in the double-signed regime a = b = −1. We prove the first conjecture for all N ≥ 0 and strengthen nonnegativity to strict positivity: via an exact telescoping identity in ℤ[z][[q]], every coefficient of (q²; q²)_(∞)F_(−1, −1, 1)(q) is a positive integer for all N ≥ 0. For the second conjecture, we prove the entire sign assertion (−1)^(N)a(N) > 0 of F_(−1, −1, −1)(q) = ∑_(N ≥ 0)a(N)q^(N) for all N ≥ 2 (with the sharp boundary a(1) = +1), using the Rogers–Fine identity and pairwise cancellation of odd–even summands, and we obtain the manifestly positive companion product law (−q; q)_(∞)²F_(−1, −1, −1)(q) ≻ 0. For the step-2 monotonicity half of the second conjecture we prove partial positivity results; it remains open. For the third conjecture, base-q² telescoping extracts an explicit positive dominant product and four unified Heine transformations for E_(−1, −1, 1) and W_(−1, −1, 1); all-N nonnegativity remains open beyond exact finite-degree verification through q⁶⁰. In a limited search, this exact resolution was not found in the checked literature.

Open question. Continuing Andrews and El Bachraoui [cited in the paper]: (1) Are statements (A), (B) and (C) of Theorem (in the paper)(2) true? Together they give the step-2 monotonicity half of Conjecture 2. The terms with k ≥ 2 cannot be treated without those with k ∈ {0, 1}: [q²³](1 − q²)∑_(k ≥ 2)T(2, k) = −1. (2) Does Conjecture 3 hold for all N ≥ 0, i.e., are (q⁴; q⁴)_(∞)E_(−1, −1, 1)(q) and (q⁴; q⁴)_(∞)W_(−1, −1, 1)(q) coefficientwise nonnegative for all N ≥ 0? Start here. Run python3 -I -B verification/verify_tripod_qseries.py to reproduce all degree-60 witnesses, and inspect the case r = 2 of statement (B) and the degree-3 remainder term of qE_(p1)(q) in Conjecture 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| strict-positivity-sign-alternation-double-signed-reproduction-1.0.1.zip | 142,550 | `a4df25ffdb8bca953420c3130b958912f62a9bf874ebb3a7b13423a70c00feac` | [Zenodo](https://zenodo.org/records/25876684/files/strict-positivity-sign-alternation-double-signed-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_strict-positivity-sign-alternation-double-signed.pdf](Jung_2026_strict-positivity-sign-alternation-double-signed.pdf) | 128,094 | `01589adeb5ecaa5365ccc97a1cd7e8b88282bb9578674933cf73fc50eb0a7320` | [Zenodo](https://zenodo.org/records/25876684/files/Jung_2026_strict-positivity-sign-alternation-double-signed.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_tripod_qseries.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED TRIPOD_QSERIES_2612_50658`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876684](https://doi.org/10.5281/zenodo.25876684) |
| 1.0.0 | 2027-01-02 | [10.5281/zenodo.25872164](https://doi.org/10.5281/zenodo.25872164) |

## Cite

```bibtex
@misc{jung25872163,
  author = {Jung, Henry Chan},
  title = {Strict Positivity and Sign Alternation for Double-Signed Tripod Generating Functions},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876684}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
