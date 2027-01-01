# Exact Mod-6561 Quadratic Perturbation Law and Two-Digit Ternary Splitting on the Excess-5 Branch of the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25407260](https://doi.org/10.5281/zenodo.25407260) · [All versions: 10.5281/zenodo.25407259](https://doi.org/10.5281/zenodo.25407259) · [Zenodo record](https://zenodo.org/records/25407260)

**Keywords:** 3-adic valuation, Luce mixture, Laurent tower, Kummer excess, quadratic Hensel lift, ternary splitting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulo 2187 = 3⁷ to modulo 6561 = 3⁸, resolving the valuation structure of the vanishing excess-5 branch m = 729q^(′) + 122 with q^(′) ∈ {0, 1}₃^(*) and q^(′) ≡ 1 (mod 3) (where y_(3m + 1) ≡ 0 (mod 2187)). Computing S₉ = 194244099/256 shows that y(σ)² truncates at degree 8 modulo 6561, yielding the exact quadratic perturbation law y(σ) ≡ γ(σ) + 27d(σ) (mod 6561) with d(σ) ≡ (Q₂₄₃(σ) − 27 ⋅ 2⁻¹q₉(σ))γ(σ)⁻¹ (mod 243), where Q₂₄₃(σ) = 91σ² + 47σ³ + 47σ⁴ + 132σ⁵ + 135σ⁶ + 162σ⁷ + 162σ⁸ and q₉(σ) ≡ Q₉(σ)²γ(σ)⁻³ (mod 9) retains the full mod-9 quadratic residue. Evaluating all 12 core excess-5 blocks q^(′) ≤ 31 (plus the extended block pairs q^(′) ∈ {36, 37, 39, 40}) reveals that v₃(y_(3m + 1)) = 7 is not uniform on the q^(′) ≡ 1 (mod 3) branch: it splits cleanly by the second ternary digit d₁ = ⌊q^(′)/3⌋ mod 3. When q^(′) ≡ 4 (mod 9) (d₁ = 1), y_(3m + 1) ≡ 2187 b_(⌊q^(′)/9⌋) (mod 6561) and v₃(y_(3m + 1)) = 7; when q^(′) ≡ 1 (mod 9) (d₁ = 0), y_(3m + 1) ≡ 0 (mod 6561) and v₃(y_(3m + 1)) ≥ 8 (first instance q^(′) = 1, m = 851, k = 2554). All identities are certified by a standalone pure-Python exact verifier (23/23 checks, zero floating-point operations).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-mod-6561-quadratic-perturbation-law.pdf |  | `9540a6e3f433b802926f97552a8c7228037627a212c8dc64fe5c397e41283560` | [Zenodo](https://zenodo.org/records/25407260/files/Jung_2026_exact-mod-6561-quadratic-perturbation-law.pdf?download=1) |
| exact-mod-6561-quadratic-perturbation-law-reproduction-1.0.0.zip |  | `e9628cca68bb6e2cd34a4540e7edd3050ec1d75a2d8c3a02abe9dbacb9916d39` | [Zenodo](https://zenodo.org/records/25407260/files/exact-mod-6561-quadratic-perturbation-law-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod6561_exc5.py` (-ISB, -ISBO): `SPLITTING_SAMPLES: [(0, 7, 1458), (1, 5, 0), (3, 5, 729), (4, 4, 2187), (9, 5, 2916), (10, 1, 0), (12, 4, 5832), (13, 5,`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25407260](https://doi.org/10.5281/zenodo.25407260) |

## Cite

```bibtex
@misc{jung25407259,
  author = {Jung, Henry Chan},
  title = {Exact Mod-6561 Quadratic Perturbation Law and Two-Digit Ternary Splitting on the Excess-5 Branch of the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25407260}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
