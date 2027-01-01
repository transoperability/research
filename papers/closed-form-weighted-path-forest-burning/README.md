# Closed-Form Weighted Path-Forest Burning, Isolated-Component Separation, and Arbitrary-Weight Spider Avoidance Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25625739](https://doi.org/10.5281/zenodo.25625739) · [All versions: 10.5281/zenodo.25625738](https://doi.org/10.5281/zenodo.25625738) · [Zenodo record](https://zenodo.org/records/25625739)

**Keywords:** graph burning, weighted path forests, weighted spiders, head-delay independence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

What is the explicit closed-form burning number of a k-component path forest under uniform vertex delay W ≥ 1, and how does it yield a head-independent bound for spiders with arbitrary vertex weights? Extending our uniform-weight spider framework (Concept DOI 10.5281/zenodo.25064290) and our two-weight head-delay studies, we answer both questions in full generality. First, by a constructive sequential-packing and boundary-waste telescoping argument, we prove that every m-vertex k-component path forest F = P_(ℓ₁) ⊔ … ⊔ P_(ℓ_(k)) with uniform delay W ≥ 1 satisfies b_W(F) ≤ ⌈√(mW)⌉ + k - 1 unconditionally. Second, we show that the linear +(k − 1) offset cannot in general be reduced to ⌊k/2⌋ even at W = 1: the 7-component forest 7P₁ has b_1(7P_1) = 7 > 6 = ⌈√(7)⌉ + ⌊ 7/2 ⌋. Third, combining this path-forest bound with head-avoidance and pointwise weight monotonicity yields the explicit closed-form bound b_w(T) ≤ ⌈(n-1)W_max^arm⌉ + k for every n-vertex k-arm spider T with arbitrary vertex weights w: V(T) → ℤ_(≥ 1), completely independent of the head delay w(h).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-weighted-path-forest-burning-reproduction-1.0.0.zip | 89,015 | `84f4387ab6f52a1bae036f93562c2114625010a23c48aecd7c1d3e291eeacf90` | [Zenodo](https://zenodo.org/records/25625739/files/closed-form-weighted-path-forest-burning-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_closed-form-weighted-path-forest-burning.pdf](Jung_2026_closed-form-weighted-path-forest-burning.pdf) | 81,697 | `72e6d954a460fb6a4cd21583bf962825a147704308739c0cde5c8b301a3e3260` | [Zenodo](https://zenodo.org/records/25625739/files/Jung_2026_closed-form-weighted-path-forest-burning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) forest=441 constructive=441 k1=18 arb=4 neg=2 total=907`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625739](https://doi.org/10.5281/zenodo.25625739) |

## Cite

```bibtex
@misc{jung25625738,
  author = {Jung, Henry Chan},
  title = {Closed-Form Weighted Path-Forest Burning, Isolated-Component Separation, and Arbitrary-Weight Spider Avoidance Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625739}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
