# Degree-35 Annihilators and Covering-Code Bounds for the Simplicity Stream Cipher

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25856781](https://doi.org/10.5281/zenodo.25856781) · [All versions: 10.5281/zenodo.25856780](https://doi.org/10.5281/zenodo.25856780) · [Zenodo record](https://zenodo.org/records/25856781)

**Keywords:** stream cipher, algebraic immunity, Boolean functions, Krawtchouk polynomials, covering codes, hybrid homomorphic encryption, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the Boolean filter function and covering-code LFSR reconstruction of the Simplicity stream cipher introduced by A. Guimarães, C. Li, and P. Méaux (arXiv:2612.49159v1, December 30, 2026). This note proves four exact results. First, keeping the original preprint’s lower bound AI(f) ≥ d + 1 = 25 (Proposition 3) on the published (N, n, d, r) = (400, 99, 24, 31) instance, we construct 14 linearly independent degree- ≤ 35 annihilators (7 for f and 7 for 1 + f) using multi-slice periodic annihilators and a pigeonhole independent-set non-vanishing argument (requiring r odd), certifying AI(f) ∈ [25, 35]. The number 35 is strictly the exact minimum degree within the symmetric-basis annihilator family, not a proof that general algebraic immunity equals 35, and does not affect 128-bit security. Second, pairing opposite Hamming slices E_(k, n) and E_(n − k, n) via binary Krawtchouk polynomials reduces the extremal Walsh penalty in Proposition 4 from ∑_k=0^dC(n,k) to C(n − 1, d) for all f ∈ ℱ_(n, d, r) (a 1.9088× reduction at (99, 24)), and proves that all 2^(n − 1) even-weight Walsh coefficients vanish identically exclusively in the upper-slice identity-permutation regime P_(k) = id. Third, generating functions collapse Proposition 5 to exact closed-form mean and variance for arbitrary covering radius ρ ≥ 1; auditing Table 2 (N = 400) reveals a dual diagnosis at 𝔫 = 10: exact mean 77.8125 for printed ℓ = 54 versus printed 77.85 (which equals the exact mean 77.8515625 for ℓ = 53), plus truncation-versus-rounding differences at 𝔫 = 20, 25. Fourth, resolving Section 5 Open Problem #2 asymptotically, we prove that fixing the addition budget t = ρN/𝔫 locks the exponent N/t invariant in ρ and yields the universal sphere-covering floor m(ρ, t) ≥ c_(ρ) t 2^(N/t) − O(t) with c_(ρ) = Γ(ρ + 1)^(1/ρ)/ρ strictly decreasing to 1/e ≈ 0.3679, while amalgamated direct sums (ADS) of normal codes yield concrete ρ ≤ 3 Pareto points on N = 400 at t = 48, 60, 75.

Open question. (i) Do non-symmetric annihilators strictly below degree 35 exist for the published (99, 24, 31) matchings A₀, …, A₂₄? (ii) Can a slice-indexed bound B_(r, k, n) decaying away from k = n/2 tighten the dominant intermediate-slice term (n-2d-1)/(2)B_r,n in Proposition 4? (iii) Cross-checking Propositions 3–5 and Table 2 against the September 2026 ORBilu deposit. Start here. Run python3 -I -B verify_simplicity_hhe_bounds.py and inspect all 7 explicit witness vectors and Table 2 rows.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| degree-35-annihilators-covering-code-bounds-reproduction-1.0.0.zip | 166,747 | `b688685ed02f67b7213dd4c4a2f555f537b90879f9f89de2b124a21533277908` | [Zenodo](https://zenodo.org/records/25856781/files/degree-35-annihilators-covering-code-bounds-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_degree-35-annihilators-covering-code-bounds.pdf](Jung_2026_degree-35-annihilators-covering-code-bounds.pdf) | 140,167 | `04165929df93fddb94a06c6132469225399196885aa99332301ea5e0eac9f471` | [Zenodo](https://zenodo.org/records/25856781/files/Jung_2026_degree-35-annihilators-covering-code-bounds.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `SimplicityHHEBounds.lean`, `paper.tex`, `verify_simplicity_hhe_bounds.c`, `verify_simplicity_hhe_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SimplicityHHEBounds.lean`: `'SimplicityHHEBounds.thm_22_golay_perfect_rho3_exact' does not depend on any axioms`
- `verify_simplicity_hhe_bounds.c` (-O0, -O3): `PASS_ALL SIMPLICITY_HHE_BOUNDS THM1=7/7 THM2=PASS THM3=5/5 THM4=PASS`
- `verify_simplicity_hhe_bounds.py` (-ISB, -ISBO): `PASS_ALL SIMPLICITY_HHE_BOUNDS THM1=7/7 THM2=PASS THM3=5/5 THM4=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25856781](https://doi.org/10.5281/zenodo.25856781) |

## Cite

```bibtex
@misc{jung25856780,
  author = {Jung, Henry Chan},
  title = {Degree-35 Annihilators and Covering-Code Bounds for the Simplicity Stream Cipher},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856781}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
