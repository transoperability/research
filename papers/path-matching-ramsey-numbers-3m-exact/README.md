# Path-Matching Ramsey Numbers for 3m, Exact Sawtooth Classification, and Complete Resolution for 6

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25825061](https://doi.org/10.5281/zenodo.25825061) · [All versions: 10.5281/zenodo.25825060](https://doi.org/10.5281/zenodo.25825060) · [Zenodo record](https://zenodo.org/records/25825061)

**Keywords:** path-matching Ramsey numbers, clique edge-coverings, sawtooth classification, multicolor Ramsey theory, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Extending DeBiasio–Gyárfás–Sárk "ozy (2021, arXiv:1909.01920, Problem 1.2) and Aofei Hu and Ye Wang (arXiv:2612.46101v1, December 26, 2026; bibliographic metadata, Remark 2.6, and Lemma 2.3 numbering read from the retrieved e-print TeX source), we prove four theorems on the multicolor path-matching Ramsey numbers R_(r)^(PM)(3m). Define N_(r) = min {n ≥ 2: C(n, 2) > r}, M₁(m, r) = min {c ≥ 2m + 1: C(c + m − 1, 2) > C(3m − 1, 2) + r − 1}, and let M₂(m, r) be the exact two-clique shift. First, we prove R_(r)^(PM)(3m) = r(m − 1) + max {N_(r), M₁(m, r)} for all m ≥ 2, r ≥ (7m² + 5m)/2 (sharp at m = 2, r = 19 and m = 3, r = 39), and strengthen this via pairwise clique overlap to r≥ r^*(m)=C(⌈(5m+5)/2⌉+m-2,2)-C(3m-1,2)+1∼(13)/(8)m^2 for all m ≥ 4. Second, for all m ≥ 4, r ≥ 2, Hu–Wang’s formula R_(r)^(PM)(3m) = r(m − 1) + N_(r) holds if and only if r ≥ 2m(4m − 1) or N_(r) ∈ {4m − 2, 4m − 1, 4m} with r(N_r+m-1,2)-C(3m-1,2) (exactly 6m sub-threshold values). Third, we completely resolve R_(r)^(PM)(6) = r + max {N_(r), M₁(2, r), M₂(2, r)} for all r ≥ 2, identifying the exact two anomalous 2-clique jumps at r ∈ {11, 18}. Fourth, M₂(m, r) > max {N_(r), M₁(m, r)} holds if and only if (m, r) ∈ {(2, 11), (2, 18), (3, 27), (3, 38)}. All exact identities, inequalities, and finite covering checks are certified by zero-dependency Python, ISO C99, and pure Init Lean 4.35.0 companions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| path-matching-ramsey-numbers-3m-exact-reproduction-1.0.0.zip |  | `4d80c3f062c0eb9a17706d83b60ef5223e02194eaa4f1e3312bf428dd384a995` | [Zenodo](https://zenodo.org/records/25825061/files/path-matching-ramsey-numbers-3m-exact-reproduction-1.0.0.zip?download=1) |
| Jung_2026_path-matching-ramsey-numbers-3m-exact.pdf |  | `ef26a66f3964ac6190fa91da1ef9adb095defcfba829903aa3a69efd9adb7e57` | [Zenodo](https://zenodo.org/records/25825061/files/Jung_2026_path-matching-ramsey-numbers-3m-exact.pdf?download=1) |

## Machine check before release

- `verify_path_matching_ramsey_3m_2612_46101.c` (-O0, -O3): `RSTAR_WITNESSES: m=4:51/120 m=10:225/780 m=14:406/1540 m=20:775/3160 m=50:4375/19900`
- `verify_path_matching_ramsey_3m_2612_46101.lean`: `'HuWang261246101.thm20_reduction_factor_witnesses' does not depend on any axioms`
- `verify_path_matching_ramsey_3m_2612_46101.py` (-ISB, -ISBO): `RSTAR_WITNESSES: m=4:51/120 m=10:225/780 m=14:406/1540 m=20:775/3160 m=50:4375/19900`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825061](https://doi.org/10.5281/zenodo.25825061) |

## Cite

```bibtex
@misc{jung25825060,
  author = {Jung, Henry Chan},
  title = {Path-Matching Ramsey Numbers for 3m, Exact Sawtooth Classification, and Complete Resolution for 6},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825061}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
