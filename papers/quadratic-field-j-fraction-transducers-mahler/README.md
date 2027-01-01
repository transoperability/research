# Quadratic-Field J-Fraction Transducers for Mahler-Product Hankel Determinants

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25824866](https://doi.org/10.5281/zenodo.25824866) · [All versions: 10.5281/zenodo.25824864](https://doi.org/10.5281/zenodo.25824864) · [Zenodo record](https://zenodo.org/records/25824866)

**Keywords:** Mahler products, Hankel determinants, J-fractions, automatic sequences, quadratic fields, b-kernel, B2AGI, Transoperability, Theory of Transoperability, ToT, $J$-fractions, $b$-kernel

## Abstract

We study the Hankel determinants H_(n)(f) = det (f_(i + j))_(0 ≤ i, j ≤ n − 1) of Mahler products G(x) = ∏_(k ≥ 0)ρ(x^(b^(k))) and shifted series f = (G − 1)/x in bases b ∈ {3, 5}, addressing three open conjectures (M:conj:M3, conj:G2, conj:M1) and the Part M p = 7 open remark in Guo-Niu Han’s Nonvanishing of the Hankel determinants of Mahler products (arXiv:2612.42464v1; math.NT, math.CO). We construct five characteristic-zero block-synchronizing base-b Möbius transducers over Q(√(-5)), ℚ(ω), and ℚ(ϕ) whose emitted J-fraction coefficients lie strictly in Z[√(-5)], ℤ[ω], and ℤ[ϕ], respectively. Every emit step satisfies the explicit unit constant-term hypothesis c₀ = 1 and v ≠ 0. We prove exact minimal b-kernel sizes via complete closed state tables with pairwise-distinguishing witnesses at indices n ≤ 3 (7 for Theorem 1, collapsing to 2 at p = 5 via direct integral J-fraction reduction; 14 for Theorems 2a–2b; 13 for Theorems 3a–3b), establish exact Hankel determinant laws incorporating the f(0)^(n) factor (H_(n)(G_(s)) = 2^(n − 1), H_(n)⁶ = 1, N(H_(n)) = ±1), and settle 8,184 open finite-search polynomial instances across infinite prime progressions. All finite transducer steps, kernel minimality witnesses, and modular reductions are checked by an accompanying integer-only Python script, a float-free ISO C99 program, and a pure-Init Lean 4 file.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quadratic-field-j-fraction-transducers-mahler.pdf |  | `bc3838ba0cf39ce636137446fa9deb3953b09138c2545298ce800baa3f08f850` | [Zenodo](https://zenodo.org/records/25824866/files/Jung_2026_quadratic-field-j-fraction-transducers-mahler.pdf?download=1) |
| quadratic-field-j-fraction-transducers-mahler-reproduction-1.0.0.zip |  | `d2ba82f8cf6fb3411622d7af02e45ad8658c51f6007eec11b60530eec428b0f8` | [Zenodo](https://zenodo.org/records/25824866/files/quadratic-field-j-fraction-transducers-mahler-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_mahler_hankel_quadratic_fields.c` (-O0, -O3): `PASS_ALL: CHAR0_SYNC=5/5 KERNELS=7/14/14/13/13 THM1_MOD_H2POW=7/7 THM2_MOD_MU6=8/8 THM3_MOD_UNIT=5/5 OPEN_SETTLED=8184`
- `verify_mahler_hankel_quadratic_fields.lean`: `'HanMahlerHankelQuadratic.norm_mul_eisenstein' depends on axioms: [propext, Quot.sound]`
- `verify_mahler_hankel_quadratic_fields.py` (-ISB, -ISBO): `PASS_ALL: CHAR0_SYNC=5/5 KERNELS=7/14/14/13/13 THM1_MOD_H2POW=7/7 THM2_MOD_MU6=8/8 THM3_MOD_UNIT=5/5 OPEN_SETTLED=8184`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824866](https://doi.org/10.5281/zenodo.25824866) |

## Cite

```bibtex
@misc{jung25824864,
  author = {Jung, Henry Chan},
  title = {Quadratic-Field J-Fraction Transducers for Mahler-Product Hankel Determinants},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824866}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
