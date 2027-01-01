# Exact Mod-81 Reduction, the Square-Root Law modulo 27, and a Kummer 3-Adic Valuation Theorem for the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25405083](https://doi.org/10.5281/zenodo.25405083) · [All versions: 10.5281/zenodo.25405082](https://doi.org/10.5281/zenodo.25405082) · [Zenodo record](https://zenodo.org/records/25405083)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 3-adic valuation, Kummer theorem, central binomial coefficients, quadratic field, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_*(v) = v r(1/v)^2 = ∑_k=0^∞ c_k v^1-k over Q(√(6)) from Suleymanov (2026), our preceding mod-9 analysis wrote r(3σ) = 2 + π y(σ) + 3 z(σ) (𝒪₃ = ℤ₃[π], π = √(6)), proving z ≡ 0 (mod 3) and y(σ)² ≡ 1 − σ (mod 3) for all orders k ≥ 0, which settled the non-zero (0-excess) half of the empirical Kummer valuation law v₃(r_(k)^((b))) = −k + v₃C(2⌊k/3⌋, ⌊k/3⌋). Here we lift the exact polynomial reduction first to modulus 27 and then to modulus 81. Writing r(3σ) = 2 + πy + 9w (w ∈ ℤ₃[[σ]]), the mod-27 identity forces y² ≡ 1 + 14σ (mod 9) and w(σ) ≡ 2σ + σ² (mod 3). Substituting r(3σ) = 2 + πy + 18σ + 9σ² + 27u and y² = 1 + 41σ + 9e yields the remarkably compact exact mod-81 identity F(r, a, b, 3σ) ≡ 54 e + 27πy (e − u) (mod 81). Because F = 0 and y(0) = 1 is a unit in 𝔽₃[[σ]], this forces both e ≡ 0 (mod 3) and u ≡ 0 (mod 3) unconditionally for all σ, proving two all-order laws: y(σ) 1 + (σ)/(2) 27 r^(a)(3σ) 2 + 18σ + 9σ^2 81, so v₃(r_(k)^((a))) ≥ −k + 4 for every k ≥ 3. Combining the mod-27 square-root law with an exact base-3 carry proof of the identity v₃(C(1/2, k)2^(−k)) = v₃C(2⌊k/3⌋, ⌊k/3⌋) for all k ≥ 0, we prove the exact 3-adic Kummer law unconditionally for every k ≥ 0 with v₃C(2⌊k/3⌋, ⌊k/3⌋) ≤ 2, covering all 40/40 indices 0 ≤ k ≤ 39 (22 at excess 0, 12 at excess 1, 6 at excess 2). A standalone read-only verifier passes 627/627 exact checks across four identical clean-room runs (SHA-256 7b2bf45d…39caa).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-mod-81-reduction-square-root.pdf |  | `96df8098e2c949cd71d7021eef5720f7a358b62e39434a136bcaf80d216f650c` | [Zenodo](https://zenodo.org/records/25405083/files/Jung_2026_exact-mod-81-reduction-square-root.pdf?download=1) |
| exact-mod-81-reduction-square-root-reproduction-1.0.0.zip |  | `cf8975bd7c9ee77fe79038311738bbf366d75a9d2a884a097c5f21fbfae94ed5` | [Zenodo](https://zenodo.org/records/25405083/files/exact-mod-81-reduction-square-root-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod81_sqrt.py` (-ISB, -ISBO): `EXCESS_COUNTS=0:22,1:12,2:6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405083](https://doi.org/10.5281/zenodo.25405083) |

## Cite

```bibtex
@misc{jung25405082,
  author = {Jung, Henry Chan},
  title = {Exact Mod-81 Reduction, the Square-Root Law modulo 27, and a Kummer 3-Adic Valuation Theorem for the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405083}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
