# No Two-Component Luce-Mixture Trisecants on Graphs Containing a Triangle

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25404987](https://doi.org/10.5281/zenodo.25404987) · [All versions: 10.5281/zenodo.25404986](https://doi.org/10.5281/zenodo.25404986) · [Zenodo record](https://zenodo.org/records/25404987)

**Keywords:** Luce mixtures, discrete choice identification, trisecants, triangle obstruction, harmonic mean, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Can a finite mixture of two Luce (multinomial logit) decision-makers produce three distinct, strictly collinear choice-probability vectors across all menus of a graph containing a triangle K₃? Motivated by the pair-augmentation identification framework of Suleymanov (2026, arXiv:2612.24954v1), where bipartite graphs admit exact pointwise collinearity even with arbitrarily many edges while an odd cycle broke a specific rational witness, we prove an unconditional impossibility theorem: no finite K = 2 Luce mixture admits a non-trivial trisecant on any graph containing K₃, for any affine parameter λ ∈ ℝ {0, 1} and any positive utility weights. The proof requires no calculus, no case splits, and no computer assistance. Rewriting pair choice probabilities via the weighted harmonic mean cancels all linear terms and isolates an exact variance-defect equation whose positive kernel forces global sign locking, eliminates both λ and all utility-difference scales on a triangle, and reduces the three edges to a parameter-free cocycle identity R(w_(a), w_(b)) R(w_(b), w_(c)) = R(w_(a), w_(c)). Three one-line polynomial identities then prove R(w_a,w_b) R(w_b,w_c) > (√(w_a))/(√(w_a)-1)(√(w_c)+1)/(√(w_c)) > R(w_a,w_c) for all w_(a), w_(b), w_(c) > 1. Every algebraic identity, positivity inequality, and sign dichotomy is cross-verified in pure-Fraction Python arithmetic (1,847/1,847 exact checks passing; 3/3 negative controls aborting cleanly).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| no-two-component-luce-mixture-trisecants-reproduction-1.0.0.zip |  | `940645be4bcbc67d45d89a246e065a679aed3d1916e69b95475ff27dcde5e3d6` | [Zenodo](https://zenodo.org/records/25404987/files/no-two-component-luce-mixture-trisecants-reproduction-1.0.0.zip?download=1) |
| Jung_2026_no-two-component-luce-mixture-trisecants.pdf |  | `287fbbc264aa5509de03bc89c1d91f7a023f06e5c65805b835d3352e6fd920ca` | [Zenodo](https://zenodo.org/records/25404987/files/Jung_2026_no-two-component-luce-mixture-trisecants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k3_no_trisecant.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404987](https://doi.org/10.5281/zenodo.25404987) |

## Cite

```bibtex
@misc{jung25404986,
  author = {Jung, Henry Chan},
  title = {No Two-Component Luce-Mixture Trisecants on Graphs Containing a Triangle},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404987}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
