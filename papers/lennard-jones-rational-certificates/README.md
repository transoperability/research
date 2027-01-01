# Exact Rational Certificates for Lennard-Jones Candidate Shells: N = 6 Octahedron, N = 5, 7 Stationary-Point Brackets, and the N = 13 Icosahedral vs. Cuboctahedral Comparison

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25711971](https://doi.org/10.5281/zenodo.25711971) · [All versions: 10.5281/zenodo.25621079](https://doi.org/10.5281/zenodo.25621079) · [Zenodo record](https://zenodo.org/records/25711971)

**Keywords:** Lennard-Jones clusters, exact rational certificates, spectral Gram relaxation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present machine-checkable, floating-point-free rational and quadratic-field certificates for candidate shells of small and medium Lennard-Jones (LJ) clusters, building on and clearly separated from Xinze Li’s global optimality and uniqueness proof for N = 6, 7 via spectral Gram relaxations (arXiv:2611.37098v1). First, we give explicit exact sum-of-squares (SOS) and polynomial identities for the centered Gram trace identity across all N, convex tangent lower supports and elementary secant (chord) upper bounds in t = s⁻³, the N = 2, 3, 4 simplex equilibria, and the N = 6 regular octahedron (E₆^(oct) ≥ −3267/257, attained at t^(*) = 264/257). The secant upper bound plays no role in certifying energy lower bounds, unlike Li’s Bernstein quadratic lower minorants in the squared-distance variable. Second, within the physical domain w > 0, we certify derivative sign-change stationary-point brackets and exact endpoint evaluations for the N = 5 (D_(3h)) trigonal bipyramid in ℚ and the N = 7 (D_(5h)) pentagonal bipyramid in Q(√(5)) without floating-point rounding. Using pure-Fraction interval arithmetic over 200 subintervals of [984238/10⁶, 984239/10⁶], we further prove |E₇^(′)(r)| ≤ 1.374 × 10⁻⁴ and enclose the interior minimum inside (−16505384168151/10¹², −16505384167958/10¹²) (width 1.93 × 10⁻¹⁰). Third, we prove an exact rational comparison for N = 13 under uniform radial scaling between the I_(h) Mackay icosahedron and the O_(h) FCC cuboctahedron: conjugate cancellation in Q(√(5)) reduces the icosahedral energy to a purely rational quadratic with exact minimum −287282/6481 ≈ −44.32680142, lying strictly below the cuboctahedral minimum −736997334/18026329 ≈ −40.88449368 by the exact rational gap 402160126124/116828638249. This N = 13 result certifies the two-shell comparison under uniform scaling and does not prove global optimality over all configurations in Ω₁₃. All rational and Q(√(5)) identities are verified by a pure-integer Python 3.9+ suite (85/85 valid checks, 5/5 invalid-case sanity checks, plus negative-control CLI testing) and, for the integer subset (N = 6, N = 13 identities, Gram trace, and tangent/secant supports), an ISO C99 + UBSan verifier (78/78 checks). An accompanying Lean 4 source file encodes the denominator-cleared polynomial and single-coordinate integer-list identities; it was not compiled in the build environment because no Lean 4 toolchain is installed.

Open question. Global optimality for N ≥ 8 (especially N = 13): Extending the spectral Gram relaxation framework of Li [cited in the paper] to prove global optimality of the I_(h) Mackay icosahedron over all of Ω₁₃ (rather than only relative to the uniformly scaled O_(h) cuboctahedron) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_lennard-jones-rational-certificates.pdf |  | `39b8cac1082481c62e4c05a29ad4530ba8af04bd98c1985b21beca9d4b2aefad` | [Zenodo](https://zenodo.org/records/25711971/files/Jung_2026_lennard-jones-rational-certificates.pdf?download=1) |
| lennard-jones-rational-certificates-reproduction-1.0.1.zip |  | `bec2b1ce89c09901e2b050a258d424a747c377892b3df53067929415c03e0746` | [Zenodo](https://zenodo.org/records/25711971/files/lennard-jones-rational-certificates-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LennardJonesSpectralGram.lean`: `compiled, no output`
- `verify_lennard_jones_spectral_gram.c` (-O0, -O3): `C99 UBSan VERIFY: LJ6Oct=31 LJ13Icos=24 GramSupports=23 | total=78 ALL_PASS`
- `verify_lennard_jones_spectral_gram.py` (-ISB, -ISBO): `ALL_PASS: valid=85/85 invalid=5/5 audit=OK`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25711971](https://doi.org/10.5281/zenodo.25711971) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621080](https://doi.org/10.5281/zenodo.25621080) |

## Cite

```bibtex
@misc{jung25621079,
  author = {Jung, Henry Chan},
  title = {Exact Rational Certificates for Lennard-Jones Candidate Shells: N = 6 Octahedron, N = 5, 7 Stationary-Point Brackets, and the N = 13 Icosahedral vs. Cuboctahedral Comparison},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25711971}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
