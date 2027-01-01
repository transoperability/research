# Exact Rational Certificates for Lennard-Jones Clusters: Formalizing N = 6, 7 Bounds and Comparing N = 13 Icosahedral vs. Cuboctahedral Shells

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25621080](https://doi.org/10.5281/zenodo.25621080) · [All versions: 10.5281/zenodo.25621079](https://doi.org/10.5281/zenodo.25621079) · [Zenodo record](https://zenodo.org/records/25621080)

**Keywords:** Lennard-Jones clusters, exact rational certificates, spectral Gram relaxation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present machine-checkable, floating-point-free rational and quadratic-field certificates for small and medium Lennard-Jones (LJ) clusters, building on and clearly separated from Xinze Li’s global optimality and uniqueness proof for N = 6, 7 via spectral Gram relaxations (arXiv:2611.37098v1). First, we give explicit exact sum-of-squares (SOS) and algebraic identities for the centered Gram trace identity across all N, convex tangent lower supports and Bernstein secant upper supports in t = s⁻³, the N = 2, 3, 4 simplex equilibria, and the N = 6 regular octahedron (E₆^(oct) ≥ −3267/257, attained at t^(*) = 264/257). Second, within the physical domain w > 0, we certify derivative sign-change stationary-point brackets and exact endpoint evaluations for the N = 5 (D_(3h)) trigonal bipyramid in ℚ and the N = 7 (D_(5h)) pentagonal bipyramid in Q(√(5)) without floating-point rounding, bounding both N = 7 endpoint energies inside (−16505384168013/10¹², −16505384167958/10¹²). Third, we prove an exact rational comparison for N = 13 under uniform radial scaling between the I_(h) Mackay icosahedron and the O_(h) FCC cuboctahedron: conjugate cancellation in Q(√(5)) reduces the icosahedral energy to a purely rational quadratic with exact minimum −287282/6481 ≈ −44.32680142, lying strictly below the cuboctahedral minimum −736997334/18026329 ≈ −40.88449368 by the exact rational gap 402160126124/116828638249. We explicitly emphasize that this N = 13 result certifies the two-shell comparison under uniform scaling and does not prove global optimality over all configurations in Ω₁₃. All rational and Q(√(5)) identities are independently verified by a pure-integer Python 3.9+ suite (82/82 valid checks, 5/5 falsification checks) and an ISO C99 + UBSan verifier (78/78 checks), with an accompanying Lean 4 formalization of the denominator-cleared polynomial and single-coordinate integer-list identities provided.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_lennard-jones-rational-certificates.pdf](Jung_2026_lennard-jones-rational-certificates.pdf) | 65,776 | `dde88b48d9751b9a894881c61a465577e448d3b1f372bd75dbfc7ca8e519e36c` | [Zenodo](https://zenodo.org/records/25621080/files/Jung_2026_lennard-jones-rational-certificates.pdf?download=1) |
| lennard-jones-rational-certificates-reproduction-1.0.0.zip | 84,380 | `ec279e52ec51a04584ded86d2168299d997e194f3474db7db594dff65331d2de` | [Zenodo](https://zenodo.org/records/25621080/files/lennard-jones-rational-certificates-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LennardJonesSpectralGram.lean`: `compiled, no output`
- `verify_lennard_jones_spectral_gram.c` (-O0, -O3): `C99 UBSan VERIFY: LJ6Oct=31 LJ13Icos=24 GramBernstein=23 | total=78 ALL_PASS`
- `verify_lennard_jones_spectral_gram.py` (-ISB, -ISBO): `ALL_PASS: valid=82/82 invalid=5/5 audit=OK`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621080](https://doi.org/10.5281/zenodo.25621080) |

## Cite

```bibtex
@misc{jung25621079,
  author = {Jung, Henry Chan},
  title = {Exact Rational Certificates for Lennard-Jones Clusters: Formalizing N = 6, 7 Bounds and Comparing N = 13 Icosahedral vs. Cuboctahedral Shells},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25621080}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
