# Exact Mod-9 Integrality and a Frobenius Central-Binomial Congruence for the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25405055](https://doi.org/10.5281/zenodo.25405055) · [All versions: 10.5281/zenodo.25405054](https://doi.org/10.5281/zenodo.25405054) · [Zenodo record](https://zenodo.org/records/25405055)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 3-adic valuation, Frobenius congruence, Kummer theorem, central binomial coefficients, quadratic field, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_*(v) = v r(1/v)^2 = ∑_k=0^∞ c_k v^1-k over Q(√(6)) arising from Suleymanov (2026), our preceding work proved via ramified 3-adic Hensel lifting that r(3σ) ∈ r₀ + π σ 𝒪₃[[σ]] (𝒪₃ = ℤ₃[π], π = √(6)), yielding v₃(r_(k)^((a))), v₃(c_(k)^((a))) ≥ −k + 1 (k ≥ 1) and v₃(r_(k)^((b))), v₃(c_(k)^((b))) ≥ −k (k ≥ 0), and observed empirically through N = 40 the exact Kummer valuation law v₃(r_(k)^((b))) = −k + v₃C(2⌊k/3⌋, ⌊k/3⌋). Here we explain and unconditionally prove the modulo-3 (and modulo-9) origin of this law for all orders k ≥ 0. Writing r(3σ) = 2 + π y(σ) + 3 z(σ) with y, z ∈ ℤ₃[[σ]], we establish the exact polynomial identity F(2 + πy + 3z, a, b, 3σ) ≡ 3(1 − σ − y²) + 3πy(y² − (1 − σ) − z) (mod 9) in 𝒪₃[[σ]]. Since the rational part is independent of z and y(0) = 1 makes y a unit in 𝔽₃[[σ]], the equation F = 0 forces both z(σ) ≡ 0 (mod 3) and y(σ)² ≡ 1 − σ (mod 3). Consequently, for all k ≥ 1, 3^(k)r_(k)^((a)) ≡ 0 (mod 9) (strengthening the all-order bound to v₃(r_(k)^((a))) ≥ −k + 2), while in 𝔽₃[[σ]] Frobenius yields y(σ) (1 + σ + σ^2)∑_m=0^∞ C(2m,m)σ^3m 3, proving the exact length-3 block-constancy law 3^(k)r_(k)^((b)) ≡ 3^(k)c_(k)^((b)) ≡ 3^(k)q_(k)^((b)) ≡ − 3^(k)a_(k)^((b)) ≡ C(2⌊k/3⌋, ⌊k/3⌋) (mod 3) (∀ k ≥ 0). This unconditionally proves the non-zero half of the 3-adic Kummer law: v₃(r_(k)^((b))) = v₃(c_(k)^((b))) = −k whenever every base-3 digit of ⌊k/3⌋ lies in {0, 1}. A read-only pure-integer and pure- verifier confirms both the symbolic mod-9 identity and all 40 orders (0 ≤ k ≤ 39,325/325 exact checks, SHA-256 37b5f0f0…429b2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-mod-9-integrality-frobenius-central-reproduction-1.0.0.zip |  | `3f8c7dbd28c14effe2b74586beb71964888b8de9b288d3bc4bbb35928814571b` | [Zenodo](https://zenodo.org/records/25405055/files/exact-mod-9-integrality-frobenius-central-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-mod-9-integrality-frobenius-central.pdf |  | `6992fc7afea572049fff81101a6018a2788d9a98e1e21b996b402a5af63d35d8` | [Zenodo](https://zenodo.org/records/25405055/files/Jung_2026_exact-mod-9-integrality-frobenius-central.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod3_frobenius.py` (-ISB, -ISBO): `V3_R39_B=-39`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405055](https://doi.org/10.5281/zenodo.25405055) |

## Cite

```bibtex
@misc{jung25405054,
  author = {Jung, Henry Chan},
  title = {Exact Mod-9 Integrality and a Frobenius Central-Binomial Congruence for the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405055}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
