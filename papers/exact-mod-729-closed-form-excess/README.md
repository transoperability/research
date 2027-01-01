# Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and Three-Index Drop to (3,5,3) in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25497096](https://doi.org/10.5281/zenodo.25497096) · [All versions: 10.5281/zenodo.25405863](https://doi.org/10.5281/zenodo.25405863) · [Zenodo record](https://zenodo.org/records/25497096)

**Keywords:** 3-adic valuation, Luce mixture, Laurent tower, Kummer excess, central binomial coefficients, Wilson reduction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulo 243 to modulo 729 = 3⁶. Because the sixth quartic Hensel coefficient S₆ = −45291/16 is divisible by 3, the k = 6 term 3⁵S₆/2 vanishes modulo 729, leaving y(σ)² of degree 5 modulo 729. Since 27² ≡ 0 (mod 729), writing y(σ) = γ(σ) + 27δ̃(σ) yields the exact perturbation law δ̃(σ) ≡ (10σ² + 20σ³ + 20σ⁴ + 24σ⁵)γ(σ)⁻¹ (mod 27). For every block index m ≡ 5 (mod 9), the first three terms cancel identically modulo 27, giving the exact middle-term congruence δ̃_(3m + 1) ≡ −9b_(m − 1) (mod 27), where b_(n) ∈ {0, 1, 2} is the base-3 unit residue of C(2n, n). Combined with a six-step Wilson reduction for the baseline series γ(σ), this resolves two opposing deviations from the Kummer baseline v₃(y_(3m + 1)) = t on blocks m = 3^(t + 1)q^(′) + (3^(t) + 1)/2 (q^(′) ∈ {0, 1}₃^(*)): at t = 5 the middle term cancels completely to (3, ≥ 6, 3), whereas for every t ≥ 6 the baseline vanishes modulo 729 while −243b_(m − 1) persists, forcing v₃(y_(3m + 1)) = 5 permanently, i.e. the three-index drop (v₃(y_(3m)), v₃(y_(3m + 1)), v₃(y_(3m + 2))) = (3, 5, 3) given the outer barrier v₃(y_(3m)) = v₃(y_(3m + 2)) = 3 (verified exactly for all 31 blocks with 4 ≤ t ≤ 8 and 3m + 2 ≤ 30000). All identities are certified by a standalone pure-Python exact verifier (97/97 checks, zero floating-point operations).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-mod-729-closed-form-excess.pdf](Jung_2026_exact-mod-729-closed-form-excess.pdf) | 147,102 | `1d69778ffd10133d7a9deaf35a7d2107ffda3e914e830457a35ec33ca7a556a9` | [Zenodo](https://zenodo.org/records/25497096/files/Jung_2026_exact-mod-729-closed-form-excess.pdf?download=1) |
| exact-mod-729-closed-form-excess-reproduction-1.0.1.zip | 187,357 | `81f7b652fb792bca1159cad563863014de5b00c5feb06b20c8c8cd02ecfd42b6` | [Zenodo](https://zenodo.org/records/25497096/files/exact-mod-729-closed-form-excess-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod729_tower.py` (-ISB, -ISBO): `M365_Y729: [27, 486, 513]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25497096](https://doi.org/10.5281/zenodo.25497096) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405864](https://doi.org/10.5281/zenodo.25405864) |

## Cite

```bibtex
@misc{jung25405863,
  author = {Jung, Henry Chan},
  title = {Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and Three-Index Drop to (3,5,3) in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25497096}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
