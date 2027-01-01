# Minimal Balanced Exponential Clocks for Integer Linear Constraint Loops

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25786192](https://doi.org/10.5281/zenodo.25786192) · [All versions: 10.5281/zenodo.25736496](https://doi.org/10.5281/zenodo.25736496) · [Zenodo record](https://zenodo.org/records/25786192)

**Keywords:** linear constraint loops, termination undecidability, exponential clocks, Diophantine equations, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Karimov, Ouaknine, and Worrell (arXiv:2612.41275, December 2026) proved that termination is undecidable for linear constraint loops Ax + Bx^(′) ≥ c over the integers ℤ^(d), using a three-account exponential clock with multipliers (64,128,256) to simulate Diophantine word passes. They did not claim that (64,128,256) is minimal or analyze two-account obstructions. We determine the structural boundary of balanced common-target clocks satisfying b₁^(d₁) = ⋯ = b_(m)^(d_(m)) = H (1 < b₁ < ⋯ < b_(m), d₁ > ⋯ > d_(m) ∈ ℤ_(> 0)). First, for m = 2, an explicit three-payment cheating schedule with R_(r − 1) = 0 (zero payment at the prescribed release step r − 1) empties both accounts whenever H ≥ H₀(b₁, b₂) = (b₁ + b₂)(b₁² + b₁b₂ + b₂²)/(b₁b₂). Second, for m = 3, least-common-multiple factorization forces a common integer base, making (2, 4, 8) componentwise minimal; a complete case-by-case proof establishes soundness under a strengthened P = 1 regime that contains the original opening rules of Karimov et al., yielding standalone clock reductions of 32× in maximum multiplier, 4.67× in duration, and 28× in peak bit length. The peak-minimal clock is (2, 4, 16): every balanced three-account clock has peak H ≥ 16 with equality only there, and it is sound under P = 1 with peak 2^(4h) (42× fewer peak bits, 7× shorter duration, and 16× smaller maximum multiplier than (64,128,256)). Third, every duration-minimal clock (B², B³, B⁶) (B ≥ 2) is sound under P = 1 with duration 3h and equal gaps (h, h), and (4, 8, 64) is the componentwise smallest among them (9.33× shorter than 28h); (3, 9, 27) is sound at P = 1, and k = 3 ((8, 16, 32)) is the sharp single-step margin threshold on (2^(k), 2^(k + 1), 2^(k + 2)). Exact checks are provided in Lean 4, pure Python, and float-free ISO C99.

Open question. (1) Does substituting (4, 8, 64) into the full Sections 4–5 reduction of [cited in the paper] yield a strictly smaller explicit undecidable dimension d_(min) than the (64,128,256) construction? (2) Can unbalanced openings or weighted payments α₁R_(t), α₂R_(t) yield a sound two-account clock family, with durations growing with h, without future deposits? Start here. Reproduce the exact (2, 4, 8) and (4, 8, 64) margins and negative controls from the companion archive via python3 -I -S -B verify_minimal_clocks.py (and --negative 1 through 4), then inspect MinimalExponentialClocks.lean (t01–t16) as the …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_minimal-balanced-exponential-clocks-integer-linear.pdf |  | `a4786ef123b5dd8ff9aa86ce5f3fc5865a47f04c98daaf8b4a80159d187ceca6` | [Zenodo](https://zenodo.org/records/25786192/files/Jung_2026_minimal-balanced-exponential-clocks-integer-linear.pdf?download=1) |
| minimal-balanced-exponential-clocks-integer-linear-reproduction-1.0.8.zip |  | `b2a8657f4eb66099eea6a4c05c7e0a3f1110a82560393b04c1d8ee262eb2e68f` | [Zenodo](https://zenodo.org/records/25786192/files/minimal-balanced-exponential-clocks-integer-linear-reproduction-1.0.8.zip?download=1) |

## Machine check before release

- `MinimalExponentialClocks.lean`: `'BalancedExponentialClocks.t16_pell_32_pass_cert' does not depend on any axioms`
- `verify_minimal_clocks.c` (-O0, -O3): `ALL_CHECKS=PASS`
- `verify_minimal_clocks.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25786192](https://doi.org/10.5281/zenodo.25786192) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25772943](https://doi.org/10.5281/zenodo.25772943) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25755834](https://doi.org/10.5281/zenodo.25755834) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25746517](https://doi.org/10.5281/zenodo.25746517) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25741345](https://doi.org/10.5281/zenodo.25741345) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25736497](https://doi.org/10.5281/zenodo.25736497) |

## Cite

```bibtex
@misc{jung25736496,
  author = {Jung, Henry Chan},
  title = {Minimal Balanced Exponential Clocks for Integer Linear Constraint Loops},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25786192}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
