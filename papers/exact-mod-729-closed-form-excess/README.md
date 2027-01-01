# Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and Three-Index Drop to (3,5,3) in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25748189](https://doi.org/10.5281/zenodo.25748189) · [All versions: 10.5281/zenodo.25405863](https://doi.org/10.5281/zenodo.25405863) · [Zenodo record](https://zenodo.org/records/25748189)

**Keywords:** 3-adic valuation, Luce mixture, Laurent tower, Kummer excess, central binomial coefficients, Wilson reduction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulo 243 to modulo 729 = 3⁶. Because the sixth quartic Hensel coefficient S₆ = −45291/16 is divisible by 3, the k = 6 term 3⁵S₆/2 vanishes modulo 729, leaving y(σ)² of degree 5 modulo 729. Since 27² ≡ 0 (mod 729), writing y(σ) = γ(σ) + 27δ̃(σ) yields the exact perturbation law δ̃(σ) ≡ (10σ² + 20σ³ + 20σ⁴ + 24σ⁵)γ(σ)⁻¹ (mod 27). For every block index m ≡ 5 (mod 9), the first three terms cancel identically modulo 27, giving the exact middle-term congruence δ̃_(3m + 1) ≡ −9b_(m − 1) (mod 27), where b_(n) ∈ {0, 1, 2} is the base-3 unit residue of C(2n, n). Combined with a six-step Wilson reduction for the baseline series γ(σ), this resolves two opposing deviations from the Kummer baseline v₃(y_(3m + 1)) = t on blocks m = 3^(t + 1)q^(′) + (3^(t) + 1)/2 (q^(′) ∈ {0, 1}₃^(*)): at t = 5 the middle term cancels completely to (3, ≥ 6, 3), whereas for every t ≥ 6 the baseline vanishes modulo 729 while −243b_(m − 1) persists, forcing v₃(y_(3m + 1)) = 5 permanently, i.e. the three-index drop (v₃(y_(3m)), v₃(y_(3m + 1)), v₃(y_(3m + 2))) = (3, 5, 3) with the unconditional outer barrier v₃(y_(3m)) = v₃(y_(3m + 2)) = 3 proved for every t ≥ 4 and every q^(′) ∈ {0, 1}₃^(*) (). All-order proofs replace the earlier finite checks; the standalone pure-Python exact verifier certifies 97/97 exact checks (zero floating-point operations) on the finite ranges k < 200, m ≤ 365, and q^(′) of base-3 length ≤ 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-mod-729-closed-form-excess.pdf |  | `883545031cc2eb4e7550dbb0711835892191bad3727ac49a3f65e3c756f5b5e8` | [Zenodo](https://zenodo.org/records/25748189/files/Jung_2026_exact-mod-729-closed-form-excess.pdf?download=1) |
| exact-mod-729-closed-form-excess-reproduction-1.0.2.zip |  | `8eb2e53082f26495d06226b7e01a2ff487a29f2154eb7000190d1d411cc62783` | [Zenodo](https://zenodo.org/records/25748189/files/exact-mod-729-closed-form-excess-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod729_tower.py` (-ISB, -ISBO): `M365_Y729: [27, 486, 513]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25748189](https://doi.org/10.5281/zenodo.25748189) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25497096](https://doi.org/10.5281/zenodo.25497096) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405864](https://doi.org/10.5281/zenodo.25405864) |

## Cite

```bibtex
@misc{jung25405863,
  author = {Jung, Henry Chan},
  title = {Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and Three-Index Drop to (3,5,3) in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25748189}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
