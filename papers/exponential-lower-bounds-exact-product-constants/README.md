# Exponential Lower Bounds and Exact Product Constants for the Abbe–Sandon–Shashkov–Viazovska Entropic PFR Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-24 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25593691](https://doi.org/10.5281/zenodo.25593691) · [All versions: 10.5281/zenodo.25590796](https://doi.org/10.5281/zenodo.25590796) · [Zenodo record](https://zenodo.org/records/25593691)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, entropic Polynomial Freiman--Ruzsa, Shannon entropy on, exponential lower bounds, entropic Polynomial Freiman-Ruzsa

## Abstract

We study Conjecture 7.1 of Abbe, Sandon, Shashkov, and Viazovska (2026) on an almost-exact entropic Polynomial Freiman–Ruzsa (PFR) inequality over 𝔽₂^(m), for which Park (2026, unrefereed, AI-assisted; not independently verified here) has announced an exponential upper bound. We establish four self-contained results and record one explicit arithmetic remark: (1) an exact derivation of the one-bit (m = 1) lower bound c_2(c_1) ≥ h_2(p^*(c_1))^-1 ∼ (2c_1)/(e(1+c_1)) 4^1/c_1 as c₁ ↓ 0 (refining Proposition 9.3 of Park to exact threshold and prefactor form), establishing a base-4 exponential lower bound; (2) a proof via product Bernoulli laws Ber(p)^(⊗m) and a reduced row-echelon form (RREF) coordinate-projection lower bound that any constant c₂ valid across all product Bernoulli laws Ber(p)^(⊗m) (even under arbitrary fixed additive slack η ≥ 0 and arbitrarily large entropy H(X) → ∞) must satisfy c_2 ≥ c_2^(∞)(c_1) ∼ (c_1^3)/(e^2 2) 4^1/c_1; (3) exact attainment of h₂(p^(*)(c₁))⁻¹ inside the class of invertible affine images of product Bernoulli distributions over 𝔽₂^(m); and (4) a universal small-tail doubling inequality H(X + X^(′)) − H(X) ≥ (1 − 2p)H(X) + Φ(p) in the tail mass p = 1 - max_x P(X=x) ≤ p_crit = 1 - √(1-1/e), complementing the small-entropy zero-subspace closure H(X) ≤ h₂(p^(*)(c₁)) that follows directly from Theorems 4.1 and 5.1 of Jog and Anantharam (2012). We also record the explicit arithmetic (c₁, c₂) = (11, 13) implicit in footnote 6 of Abbe et al. via the Gowers–Green–Manners–Tao entropic PFR theorem. Companion integer-bracketed point checks in Python and C, a floating-point grid check, and a Lean 4 file covering supporting integer algebra are included.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exponential-lower-bounds-exact-product-constants-reproduction-1.0.1.zip | 194,754 | `ba9396b38fea326aa8aa9613d5c82539a22738af6e24b3f104fd8443348a873f` | [Zenodo](https://zenodo.org/records/25593691/files/exponential-lower-bounds-exact-product-constants-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exponential-lower-bounds-exact-product-constants.pdf](Jung_2026_exponential-lower-bounds-exact-product-constants.pdf) | 157,312 | `62db91d49971c8037a6379094be8f8314d163faac7f746a07352ff8757222121` | [Zenodo](https://zenodo.org/records/25593691/files/Jung_2026_exponential-lower-bounds-exact-product-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `abbe_viazovska_2411_13493_entropic_pfr.lean`, `check_independent_pfr_rm.py`, `main.tex`, `verify_abbe_viazovska_2411_13493.c`, `verify_abbe_viazovska_2411_13493.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `abbe_viazovska_2411_13493_entropic_pfr.lean`: `'AbbeViazovska2411.thm16_exponential_barrier_witnesses' does not depend on any axioms`
- `verify_abbe_viazovska_2411_13493.c` (-O0, -O3): `FNV1A_64=e54d0e799ed1ca6d`
- `check_independent_pfr_rm.py` (-ISB, -ISBO): `CHECKS=31 FAILED=0`
- `verify_abbe_viazovska_2411_13493.py` (-ISB, -ISBO): `FNV1A_64=e54d0e799ed1ca6d`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25593691](https://doi.org/10.5281/zenodo.25593691) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25590797](https://doi.org/10.5281/zenodo.25590797) |

## Cite

```bibtex
@misc{jung25590796,
  author = {Jung, Henry Chan},
  title = {Exponential Lower Bounds and Exact Product Constants for the Abbe–Sandon–Shashkov–Viazovska Entropic PFR Conjecture},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25593691}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
