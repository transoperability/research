# Exact Kink-Contact Three-Point Envelopes and the Mean-Independent Third-Moment Gap on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25402906](https://doi.org/10.5281/zenodo.25402906) · [All versions: 10.5281/zenodo.25402905](https://doi.org/10.5281/zenodo.25402905) · [Zenodo record](https://zenodo.org/records/25402906)

**Keywords:** mean absolute deviation, third central moment, kink-contact law, skewness envelope, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We give the exact closed-form characterization of both kink-contact three-point families supported on [0, 1] under prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ|, and variance v = Var(X): the right-anchored family {μ − a^(*), μ, 1} and its reflected left-anchored dual {0, μ, μ + b^(*)}. Writing D = d/2 and R = 1 − μ, we show that the unique interior support displacements are a^(*) = 2v/d − (1 − μ) and b^(*) = 2v/d − μ, with exact variance feasibility ranges [v_(2pt)^(R)(μ, d), d/2] and [v_(2pt)^(L)(μ, d), d/2], respectively. Their third central moments are exact quadratics in v: μ_3^kc,R(μ,d,v) = v (2(1-μ) - (2v)/(d)), μ_3^kc,L(μ,d,v) = v ((2v)/(d) - 2μ). On the entire overlap region v ∈ [max (v_(2pt)^(L), v_(2pt)^(R)), d/2] (which covers the middle-third exclusion zone μ ∈ [1/3, 2/3] where neither boundary-clipped pocket exists), their difference simplifies to the mean-independent exact identity μ₃^(kc, R) − μ₃^(kc, L) = 2v(1 − 2v/d) ≥ 0, vanishing precisely at the top boundary v = d/2 where both collapse to {0, μ, 1} with μ₃^(top) = (d/2)(1 − 2μ). Signed skewness γ₁ = μ₃/v^(3/2) is kept distinct from squared skewness γ₁². All identities and witnesses are verified in pure exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-kink-contact-three-point-envelopes.pdf |  | `867e0a8eca83d4c7a0b1c764a9d7964a92a811df9062dad602a878672a370ea1` | [Zenodo](https://zenodo.org/records/25402906/files/Jung_2026_exact-kink-contact-three-point-envelopes.pdf?download=1) |
| exact-kink-contact-three-point-envelopes-reproduction-1.0.0.zip |  | `81cdf9d158848857d609310862bcb17ed861bfa090222bde855f4d714fc10c74` | [Zenodo](https://zenodo.org/records/25402906/files/exact-kink-contact-three-point-envelopes-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `make_figure.py`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_kink_contact.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_kink_contact.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25402906](https://doi.org/10.5281/zenodo.25402906) |

## Cite

```bibtex
@misc{jung25402905,
  author = {Jung, Henry Chan},
  title = {Exact Kink-Contact Three-Point Envelopes and the Mean-Independent Third-Moment Gap on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25402906}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
