# Error-correcting fixed-point codes for non-contingency on oriented graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25757775](https://doi.org/10.5281/zenodo.25757775) · [All versions: 10.5281/zenodo.25641092](https://doi.org/10.5281/zenodo.25641092) · [Zenodo record](https://zenodo.org/records/25757775)

**Keywords:** non-contingency logic, oriented graphs, error-correcting codes, Simplex codes, Fano plane, fixed-point capacity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let (W, A) be a finite oriented graph—an irreflexive, asymmetric directed graph on n = |W| vertices—and let 𝒟_(A): 2^(W) → 2^(W) be the non-contingency operator 𝒟_(A)(S) = {w ∈ W: A(w) ⊆ S or A(w) ⊆ W S}. We investigate the exact combinatorial and algebraic structure of the fixed-point family Fix (A) = {S ⊆ W: 𝒟_(A)(S) = S} and its extremal size Fix_(max)(n) = max_(|W| = n)|Fix (A)|. First, we prove a universal error-correcting code theorem: for every oriented graph A on n ≥ 1 vertices, regardless of out-degrees or non-linearity, Fix (A) ⊆ {0, 1}^(n) is a binary single-error-correcting code with minimum Hamming distance d_(min)(Fix (A)) ≥ 3, containing 1 = W and excluding 0 = ∅. Consequently, |Fix (A)| ≤ A(n, 3) ≤ ⌊2^(n)/(n + 1)⌋. For out-degree- ≤ 2 (linear) oriented graphs at every perfect Hamming length n = 2^(r) − 1 (r ≥ 2), the exclusion of ∅ forbids the unique [2^(r) − 1, 2^(r) − 1 − r, 3] Hamming code, sharpening the linear ceiling to |Fix (A)| ≤ 2^(n − r − 1). Second, we characterize proper fixed points via monochromatic and bichromatic vertex partitions and exhaustively certify all 59,809 labeled oriented graphs on 1 ≤ n ≤ 5 and all 3¹⁵ = 14,348,907 labeled oriented graphs on n = 6, establishing the exact sequence Fix_(max)(1..6) = (1, 1, 1, 2, 2, 4) (with Fix_(max)(5) = 2 < A(5, 3) = 4 and 7,320 maximizers at n = 6). Third, we prove that the Fano-Simplex circulant F₇ on ℤ₇ with A(i) = {i + 1, i + 3} realizes the exact [7, 3, 4] binary Simplex code (|Fix (F₇)| = 8), sharply matching the linear Hamming-forbidden ceiling at n = 7, and yields the universal exponential lower bound Fix_(max)(n) ≥ 2^(3⌊n/7⌋ + δ(n mod 7)) = Ω(2^(3n/7)). Finally, we generalize F₇ to an infinite projective circulant family F_(2^(r) − 1) (r ≥ 3) whose complemented fixed-point spaces contain the [2^(r) − 1, r, 2^(r − 1)] binary Simplex code (with exact equality verified for r ∈ {3, 4, 5, 6} at the shifts k = 3, 4, 18, 6 of and for every primitive α when r ∈ {3, 4, 5, 7, 11, 13} by the census of Remark, while equality can fail even at prime r (counterexample at r = 17); equality depends on the primitive element α, see Proposition), and certify all finite claims with standalone zero-float exact-integer Python and C99 verifiers.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_error-correcting-fixed-point-codes-fano.pdf |  | `cb4cdeb4bbfc133cdfcbc1abfcee7b780b9c4dbad6fb3033a99de504e3362edf` | [Zenodo](https://zenodo.org/records/25757775/files/Jung_2026_error-correcting-fixed-point-codes-fano.pdf?download=1) |
| error-correcting-fixed-point-codes-fano-reproduction-1.0.5.zip |  | `43f915cc455fa563dd43248f9177e22121aa4ea18eb7089f748f927396cc335d` | [Zenodo](https://zenodo.org/records/25757775/files/error-correcting-fixed-point-codes-fano-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `manifest.json`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_n6_exhaustive.c` (-O0, -O3): `ALL_CHECKS=PASS`
- `verify_fixed_point_codes.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25757775](https://doi.org/10.5281/zenodo.25757775) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25743724](https://doi.org/10.5281/zenodo.25743724) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25739629](https://doi.org/10.5281/zenodo.25739629) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25735522](https://doi.org/10.5281/zenodo.25735522) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25732650](https://doi.org/10.5281/zenodo.25732650) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641093](https://doi.org/10.5281/zenodo.25641093) |

## Cite

```bibtex
@misc{jung25641092,
  author = {Jung, Henry Chan},
  title = {Error-correcting fixed-point codes for non-contingency on oriented graphs},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25757775}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
