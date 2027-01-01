# Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25419859](https://doi.org/10.5281/zenodo.25419859) · [All versions: 10.5281/zenodo.25419858](https://doi.org/10.5281/zenodo.25419858) · [Zenodo record](https://zenodo.org/records/25419859)

**Keywords:** exact rational arithmetic, mean-MAD-variance, third-moment envelope, Markov-Krein duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Exact certification of bounded-support mean–MAD–variance third-moment envelopes joins two distinct branches: the unclipped right-endpoint envelope guarded by D < S_(L)², and the left-clipped three-point optimum on {0, μ + y₂, 1} certified by the concave dual endpoint condition Q(−L) > 0. We prove that these two boundaries are not merely close—they are algebraically identical across the entire parameter space (L, d, v) ∈ ℚ³. Specifically, letting α₁ = (2LR − d)/(2L) > 0, we establish the exact polynomial factorization D - S_L^2 = 4(2R-d) α_1(Ry_2 - L(1+L)) = (4L(2R-d) α_1)/(y_2+L) Q(-L).Consequently, (i) Q(−L) = 0 if and only if D = S_(L)², guaranteeing a zero-gap handoff between the two branches at the explicit rational variance v_(handoff)(L, d) = (C₀ − S_(L)²)/K; (ii) the contact deviation y₂^(*)(L) = L(1 + L)/R is completely independent of both MAD d and variance v; and (iii) y₂^(*)(L) < R holds if and only ifL<{1}{3}, recovering the one-third exclusion barrier from a single linear identity. Pure exact-rational verification confirms all three identities on 1,230/1,230 grid points and all 30/30 exact handoff pairs (including(L,d,v_{handoff})=({1}{5},{4}{15},{7}{75})withy_2^*={3}{10}) using only fractions.Fraction and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-polynomial-equivalence-left-clipped-dual-reproduction-1.0.0.zip | 140,950 | `e08047de8587c636cd3c2d6e5a725cf9b7798453dcbf8b47fa5989927bc53170` | [Zenodo](https://zenodo.org/records/25419859/files/exact-polynomial-equivalence-left-clipped-dual-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf](Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf) | 111,875 | `45eed2d2965527a494cebe098b9972e180c2f895c2195afb440c7a0672f5f881` | [Zenodo](https://zenodo.org/records/25419859/files/Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_handoff.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_handoff.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419859](https://doi.org/10.5281/zenodo.25419859) |

## Cite

```bibtex
@misc{jung25419858,
  author = {Jung, Henry Chan},
  title = {Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25419859}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
