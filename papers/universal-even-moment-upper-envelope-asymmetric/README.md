# Universal Even-Moment Upper Envelope on Asymmetric Supports [-L, M]: k-Invariant Regime Threshold vR, Divided-Difference Duality, and Exact Global Unpinned Extremals

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25469435](https://doi.org/10.5281/zenodo.25469435) · [All versions: 10.5281/zenodo.25469434](https://doi.org/10.5281/zenodo.25469434) · [Zenodo record](https://zenodo.org/records/25469435)

**Keywords:** moment problem, asymmetric support, even moments, sixth moment, divided difference, piecewise-polynomial duality, upper envelope, k-invariance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let 0 < d < L < M, and let 𝒫(L, M, d, v) be the class of Borel probability measures μ supported on [−L, M] satisfying 𝔼_(μ)[X] = 0, 𝔼_(μ)[|X|] = d, and 𝔼_(μ)[X²] = v, for v ∈ [d², v_(hi)] with v_hi:= (d(L+M))/(2). We solve the global upper extremal problem K_(2k)^(max)(L, M, d, v):= sup_(μ ∈ 𝒫(L, M, d, v))𝔼_(μ)[X^(2k)] simultaneously for every integer k ≥ 2 in closed form, proving a striking invariance theorem: both the regime-switching threshold v_R:= (M^2 d)/(2M - d) ∈ (d^2, v_hi) and the unique global maximizing measure are completely independent of k ≥ 2. On [d², v_(R)], a single even degree-2k dual polynomial with weighted complete-homogeneous quotient Q_(2k − 3)(u; a, M) > 0 certifies the unique interior maximizer μ_(int) on {−a, a, M} with a = (dM - v)/(M - d). On [v_(R), v_(hi)], a piecewise degree-2k dual polynomial combining the same factorization on [−L, 0] with strict convexity on [L, M] certifies the unique left-pinned maximizer μ_(pin) on {−L, −a, M} with a = v_hi - vL(1 - d/(2M)) - d/2. At v = v_(R), the envelope is C⁰ continuous with a sharp concave kink, and at v = v_(hi) it coincides with the lower envelope at the unique singleton measure. All identities, dual inequalities, and witnesses for k ∈ {2, 3, 4, 5} are certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-even-moment-upper-envelope-asymmetric-reproduction-1.0.0.zip | 369,494 | `02398c236070db65767acd6ed195f8667f917cf2d8ddbda055522503d55fc9cc` | [Zenodo](https://zenodo.org/records/25469435/files/universal-even-moment-upper-envelope-asymmetric-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-even-moment-upper-envelope-asymmetric.pdf](Jung_2026_universal-even-moment-upper-envelope-asymmetric.pdf) | 234,430 | `a4a339b2c649cbdf9e78aa906b95179bc5c49a9a2cacc7f53f833d400d82871b` | [Zenodo](https://zenodo.org/records/25469435/files/Jung_2026_universal-even-moment-upper-envelope-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_universal_even_upper.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_universal_even_upper.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469435](https://doi.org/10.5281/zenodo.25469435) |

## Cite

```bibtex
@misc{jung25469434,
  author = {Jung, Henry Chan},
  title = {Universal Even-Moment Upper Envelope on Asymmetric Supports [-L, M]: k-Invariant Regime Threshold vR, Divided-Difference Duality, and Exact Global Unpinned Extremals},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469435}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
