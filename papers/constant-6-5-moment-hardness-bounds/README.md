# Constant 6/5 Moment-Hardness Bounds for Prophet Bin Packing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25833996](https://doi.org/10.5281/zenodo.25833996) · [All versions: 10.5281/zenodo.25809491](https://doi.org/10.5281/zenodo.25809491) · [Zenodo record](https://zenodo.org/records/25833996)

**Keywords:** prophet bin packing, moment oracle, Lagrange shift, equispaced grid, minimax tightness, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Darmasubramanian, Jha, Khan, and Sreenivas (arXiv:2612.34286v1, 21 December 2026) prove that under an exact K-moment oracle for Prophet Bin Packing, every online algorithm incurs competitive ratio at least (10)/(10-α_K)-O(1/n)=1+(1/K) with α_(K) ∼ 1/K. Section 3.2 of the same paper already states, as a warm-up, that an algorithm knowing only the means incurs ratio at least 6/5, using an adversary that chooses Phase 2 after seeing the number of singleton bins; we show that this constant persists under every exact K-moment oracle. Applying classical Markov–Krein–Nudelman and Lagrange moment-matching constructions to Prophet Bin Packing, we establish a four-level separation hierarchy (no competing follow-up was found in a limited search of arXiv, Zenodo, OpenAlex, and public repositories as of December 2026). First (Theorems–), under the exact real-valued K-moment oracle (∀K ≥ 1, ∀γ > 0, ∃δ(K, γ) > 0, ∀n ≥ n₀), a positive-node Lagrange shift gives Pr (D_(B) ≤ μ) = 0 and Pr (D_(A) ≤ μ) = 1 − η → 1, yielding a K-independent randomized lower bound (6)/(5+)→ 6/5 (no half-excess loss). Second (A), on the symmetric (2m + 3)-point integer grid, the unique 1D Vandermonde annihilating measure achieves α_grid^*(2m)=C(2m+2,m+1)/2^2m+1≥(3)/(2√(2)√(m+1)) for all m ≥ 1 ((1/√(K)) vs. Θ(1/K)). Third (B), explicitly splitting squared-node Lagrange weights by ±λ√(u) satisfies all five Lemma D.1 axioms with D_(A)({μ}) → 1 and D_(B)({μ}) = 0, raising the symmetric separation to constant 10/9 (including for randomized algorithms). Fourth (), linear interpolation and a finite-a inequality prove 6/5 tight for the two-phase (1/2 − ε) adversary, and (s, r, f) profile accounting with a moment-matched Phase-2 pair gives the asymptotic lower bound CR^*(m)=1+(m-1)/(m^2+1) for m-per-bin Phase 1 (m ≥ 2) as η → 0⁺ and a → ∞, uniquely maximized at m ∈ {2, 3}.

Open question. Open: (1) Can a three-phase or multi-type K-moment-matching construction push the K-independent constant strictly above 6/5 (toward 4/3 or 3/2)? (2) When item sizes are restricted to b-bit rationals in (0, 1], what is the exact competitive-ratio frontier CR^(*)(K, b) interpolating between the coarse grid ((1/√(K))) and exact real-valued oracle (6/5)? (3) Is the asymptotic m-per-bin lower bound CR^*(m)=1+(m-1)/(m^2+1) tight for m ≥ 4? Start here: Run python3 -I -B verify_prophet_bin_packing.py from the archive root to reproduce all exact counts and checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| constant-6-5-moment-hardness-bounds-reproduction-1.0.1.zip |  | `589a27f1bb7e6e53a4d8681dc2a532284678f32d95646f0ded91cef6ad1a3fb8` | [Zenodo](https://zenodo.org/records/25833996/files/constant-6-5-moment-hardness-bounds-reproduction-1.0.1.zip?download=1) |
| Jung_2026_constant-6-5-moment-hardness-bounds.pdf |  | `0281e9287a75e1aada54e51177d3c80faa78ff69059a204c2820cb8b641de0c0` | [Zenodo](https://zenodo.org/records/25833996/files/Jung_2026_constant-6-5-moment-hardness-bounds.pdf?download=1) |

## Machine check before release

- `ProphetBinPacking.lean`: `'ProphetBinPacking.thm16_randomized_no_half_loss' depends on axioms: [propext, Quot.sound]`
- `verify_prophet_bin_packing.c` (-O0, -O3): `T4_PEAK_SET=2,3`
- `verify_prophet_bin_packing.py` (-ISB, -ISBO): `T4_PEAK_SET=2,3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25833996](https://doi.org/10.5281/zenodo.25833996) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25809492](https://doi.org/10.5281/zenodo.25809492) |

## Cite

```bibtex
@misc{jung25809491,
  author = {Jung, Henry Chan},
  title = {Constant 6/5 Moment-Hardness Bounds for Prophet Bin Packing},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833996}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
