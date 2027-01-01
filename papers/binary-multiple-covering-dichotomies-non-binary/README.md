# Binary Multiple Covering Dichotomies and Non-Binary Rigidity in Hamming Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-02 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25871088](https://doi.org/10.5281/zenodo.25871088) · [All versions: 10.5281/zenodo.25871087](https://doi.org/10.5281/zenodo.25871087) · [Zenodo record](https://zenodo.org/records/25871088)

**Keywords:** multiple covering codes, Hamming graphs, parity-spectral bounds, perfect 2-colorings, Delsarte linear programming, Krawtchouk polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT, perfect $2$-colorings

## Abstract

We address two open problems posed by Abiad, Krotov, and Reijnders (arXiv:2612.49172v1) on simple radius-1 μ-fold coverings of the Hamming graph H(n, q). First, for even q ≥ 4 and even n ≥ 2 in the single-eigenspace regime δ = min_(j)|L − qj| < q/2 (L = 1 + n(q − 1), ν = L − μ even), we prove that equality in the odd-multiplicity parity-spectral bound forces δ = 1, ν = 2, n ≡ 2 (mod q), a_(PP) = 0, a_(CP) = 2, and |P| = 2q^(n)/(n(q − 1) + 2), thereby excluding every other parameter choice in this regime, including any that passes the divisibility test, and matching an explicit construction at n = 2 (all even q ≥ 2) and for all even prime powers q = 2^(m) via duals of twice-repeated q-ary Simplex codes. Second, for the binary alphabet q = 2 only, we prove complete if-and-only-if dichotomies for both open problems: (i) for all even n ≥ 2 and odd 1 ≤ μ < n + 1, divisibility holds and equality is realized if and only if (n, μ) = (2^(k), 1) (k ≥ 1) or (2^(k) − 2, n − 1) (k ≥ 2); (ii) for all n ≥ 2 and ν in the sharp range, the full and relaxed Delsarte LPs share the same optimum if and only if ¬(n ≡ 1 (mod 4) and n ≥ 5), matching the classical Best–Brouwer bound 2^(n)/(n + 3) at n = 4k + 1. Third, for all q ≥ 3, n ≥ 3, and ν in the sharp range, we prove antipodal positivity D_(n)^(*) ≥ 0 (equality solely at (3, 4, 1)) and verify D_(i)^(*) ≥ 0 for all i on 232 triples with q ∈ {3, …, 6}, n ∈ {2, …, 12}. Existence for non-prime-power (δ = 1, ν = 2) with n > 2 (smallest case (6, 14, 69, 2)), the non-binary two-eigenspace regime δ = q/2 ≥ 3, and an analytical proof of interior positivity D_(i)^(*) ≥ 0 (3 ≤ i ≤ n − 1) for q ≥ 3 remain open. In a limited search, this exact synthesis was not found in the checked literature.

Open question. Interior non-binary positivity (q ≥ 3, 3 ≤ i ≤ n − 1). Theorem (in the paper) proves D_(n)^(*) ≥ 0 for all q ≥ 3, n ≥ 3, and ν in the sharp range, and all 232 triples in Table (in the paper) satisfy D_(i)^(*) ≥ 0 for every i. Does D_(i)^(*) ≥ 0 hold analytically for all q ≥ 3, n ≥ 2, 3 ≤ i ≤ n − 1, and ν in the sharp range?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| binary-multiple-covering-dichotomies-non-binary-reproduction-1.0.0.zip | 132,351 | `8119391b0e0b215be086e1f8b5f93cced207b13fc44ca6a69c45b84c128b7081` | [Zenodo](https://zenodo.org/records/25871088/files/binary-multiple-covering-dichotomies-non-binary-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_binary-multiple-covering-dichotomies-non-binary.pdf](Jung_2026_binary-multiple-covering-dichotomies-non-binary.pdf) | 117,322 | `0f9c733aa34d0dd0f725883a8f774ba2537b8eded677569938f8e702f4edc31f` | [Zenodo](https://zenodo.org/records/25871088/files/Jung_2026_binary-multiple-covering-dichotomies-non-binary.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multiple_covering_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED MULTIPLE_COVERING_BOUNDS_2612_49172`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-02 | [10.5281/zenodo.25871088](https://doi.org/10.5281/zenodo.25871088) |

## Cite

```bibtex
@misc{jung25871087,
  author = {Jung, Henry Chan},
  title = {Binary Multiple Covering Dichotomies and Non-Binary Rigidity in Hamming Graphs},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25871088}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
