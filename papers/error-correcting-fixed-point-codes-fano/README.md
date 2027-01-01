# Error-Correcting Fixed-Point Codes, the Fano-Simplex Threshold, and Exponential Fixed-Point Bounds for Asymmetric-Kernel Non-Contingency

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25641093](https://doi.org/10.5281/zenodo.25641093) · [All versions: 10.5281/zenodo.25641092](https://doi.org/10.5281/zenodo.25641092) · [Zenodo record](https://zenodo.org/records/25641093)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, non-contingency logic, oriented graphs, error-correcting codes, Simplex codes, fixed-point capacity

## Abstract

Let (W, A) be a finite oriented graph—an irreflexive, asymmetric directed graph on n = |W| vertices—and let 𝒟_(A): 2^(W) → 2^(W) be the non-contingency operator 𝒟_(A)(S) = {w ∈ W: A(w) ⊆ S or A(w) ⊆ W S}. We investigate the exact combinatorial and algebraic structure of the fixed-point family Fix (A) = {S ⊆ W: 𝒟_(A)(S) = S} and its extremal size Fix_(max)(n) = max_(|W| = n)|Fix (A)|. First, we prove a universal error-correcting code theorem: for every oriented graph A on n ≥ 1 vertices, regardless of out-degrees or non-linearity, Fix (A) ⊆ {0, 1}^(n) is a binary single-error-correcting code with minimum Hamming distance d_(min)(Fix (A)) ≥ 3, containing 1 = W and excluding 0 = ∅. Consequently, |Fix (A)| ≤ A(n, 3) ≤ ⌊2^(n)/(n + 1)⌋. For out-degree- ≤ 2 (linear) oriented graphs at every perfect Hamming length n = 2^(r) − 1 (r ≥ 2), the exclusion of ∅ forbids the unique [2^(r) − 1, 2^(r) − 1 − r, 3] Hamming code, sharpening the linear ceiling to |Fix (A)| ≤ 2^(n − r − 1). Second, we characterize proper fixed points via monochromatic and bichromatic vertex partitions and exhaustively certify all 59,809 labeled oriented graphs on 1 ≤ n ≤ 5, establishing Fix_(max)(1) = Fix_(max)(2) = Fix_(max)(3) = 1 and Fix_(max)(4) = Fix_(max)(5) = 2 (strictly below A(5, 3) = 4). Third, we prove that the Fano-Simplex circulant F₇ on ℤ₇ with A(i) = {i + 1, i + 3} realizes the exact [7, 3, 4] binary Simplex code (|Fix (F₇)| = 8), sharply matching the linear Hamming-forbidden ceiling at n = 7, and yields the universal exponential lower bound Fix_(max)(n) ≥ 2^(3⌊n/7⌋ + δ(n mod 7)) = Ω(2^(3n/7)). Finally, we generalize F₇ to an infinite projective circulant family F_(2^(r) − 1) (r ≥ 3) whose complemented fixed-point spaces contain the [2^(r) − 1, r, 2^(r − 1)] binary Simplex code, and verify all finite claims with a zero-float exact-integer Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_error-correcting-fixed-point-codes-fano.pdf](Jung_2026_error-correcting-fixed-point-codes-fano.pdf) | 159,877 | `b326e39f17784084d9f5e3d945e95a1141d79f9d829b26d264d80d2571a4ea18` | [Zenodo](https://zenodo.org/records/25641093/files/Jung_2026_error-correcting-fixed-point-codes-fano.pdf?download=1) |
| error-correcting-fixed-point-codes-fano-reproduction-1.0.0.zip | 209,670 | `a901a5c720c770df40c224c22b582863793164a71c0921c2e5ce6cc7011bc0ba` | [Zenodo](https://zenodo.org/records/25641093/files/error-correcting-fixed-point-codes-fano-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `manifest.json`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fixed_point_codes.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641093](https://doi.org/10.5281/zenodo.25641093) |

## Cite

```bibtex
@misc{jung25641092,
  author = {Jung, Henry Chan},
  title = {Error-Correcting Fixed-Point Codes, the Fano-Simplex Threshold, and Exponential Fixed-Point Bounds for Asymmetric-Kernel Non-Contingency},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641093}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
