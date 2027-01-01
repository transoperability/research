# Exact Mod-2187 Quadratic Perturbation Law, Universal Quadratic Residue, and Non-Uniform Excess-5 Splitting in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25406211](https://doi.org/10.5281/zenodo.25406211) · [All versions: 10.5281/zenodo.25406210](https://doi.org/10.5281/zenodo.25406210) · [Zenodo record](https://zenodo.org/records/25406211)

**Keywords:** 3-adic valuation, Luce mixture, Laurent tower, Kummer excess, central binomial coefficients, quadratic Hensel lift, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulo 729 = 3⁶ to modulo 2187 = 3⁷, resolving whether the excess-5 middle-term valuation satisfies v₃(y_(3m + 1)) = 6 uniformly across the block family m = 729q^(′) + 122 (q^(′) ∈ {0, 1}₃^(*)). At modulus 2187, the linearised Hensel approximation breaks down and a quadratic term enters: writing y(σ) ≡ γ(σ) + 27d(σ) (mod 2187) yields d(σ) ≡ (Q₈₁(σ) − 27 ⋅ 2⁻¹d₀(σ)²)γ(σ)⁻¹ (mod 81), where Q₈₁(σ) = 10σ² + 47σ³ + 47σ⁴ + 51σ⁵ + 54σ⁶ has degree 6 because S₇ = 566193/32 is divisible by 3. Using the generating-function identity B(x)² = (1 − 4x)⁻¹ ≡ (1 − x)⁻¹ (mod 3) for the base-3 central binomial residues b_(n) = C(2n, n) mod 3, we prove unconditionally that the quadratic coefficient quad_(3m + 1) ≡ 1 (mod 3) is constant across all m = 729q^(′) + 122, contributing a universal shift +729 (mod 2187). Exact evaluation across all 12 blocks with q^(′) ∈ {0, 1}₃^(*), q^(′) ≤ 31 (m ≤ 22721) refutes uniformity of v₃(y_(3m + 1)) = 6: the middle residue follows the binary-parity law y_(3m + 1) ≡ 729(1 + b_(⌊q^(′)/3⌋)) (mod 2187), yielding v₃(y_(3m + 1)) = 6 when ⌊q^(′)/3⌋ has an even number of base-3 digits equal to 1 (m = 122,851, …) and v₃(y_(3m + 1)) ≥ 7 when odd (first counterexample q^(′) = 3, m = 2309). All identities are certified by a standalone pure-Python exact verifier (73/73 checks, zero floating-point operations).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-mod-2187-quadratic-perturbation-law-reproduction-1.0.0.zip |  | `6b5539e82c14a303d2db8e238d03d33485590a638d886e5ead4628441c99c5f6` | [Zenodo](https://zenodo.org/records/25406211/files/exact-mod-2187-quadratic-perturbation-law-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-mod-2187-quadratic-perturbation-law.pdf |  | `03286c34a97a068b580fff04f69c3e4cb0c68ddd3fea853438ac049c6a0b2287` | [Zenodo](https://zenodo.org/records/25406211/files/Jung_2026_exact-mod-2187-quadratic-perturbation-law.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod2187_exc5.py` (-ISB, -ISBO): `SPLITTING_SAMPLES: [(0, 1458), (1, 1458), (3, 0), (4, 0), (9, 0), (10, 0), (12, 1458), (13, 1458), (27, 0), (28, 0), (30`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406211](https://doi.org/10.5281/zenodo.25406211) |

## Cite

```bibtex
@misc{jung25406210,
  author = {Jung, Henry Chan},
  title = {Exact Mod-2187 Quadratic Perturbation Law, Universal Quadratic Residue, and Non-Uniform Excess-5 Splitting in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406211}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
