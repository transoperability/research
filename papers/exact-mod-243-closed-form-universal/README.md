# Exact Mod-243 Closed Form, Universal Middle-Term Vanishing, and Exact Excess-4 Valuation Law in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25405837](https://doi.org/10.5281/zenodo.25405837) · [All versions: 10.5281/zenodo.25405836](https://doi.org/10.5281/zenodo.25405836) · [Zenodo record](https://zenodo.org/records/25405837)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 3-adic valuation, Kummer theorem, Wilson theorem, mod 243, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_(*)(v) = v r(1/v)² over Q(√(6)) from Suleymanov (2026), our prior mod-81 reduction refuted the all-order Kummer 3-adic valuation law and length-3 block constancy via the infinite family m = 81q^(′) + 41 (q^(′) ∈ {0, 1}₃^(*)), proving (v₃(y_(3m)), v₃(y_(3m + 1)), v₃(y_(3m + 2))) = (3, ≥ 4, 3) and establishing e = 3 as the sharp threshold. Here we lift the closed form one 3-adic level to modulus 243: using S_5 = (7595)/(16) ∈ Z[(1)/(2)], we prove unconditionally that y(σ)^2 1 + (σ)/(2) + 54σ^2 + 108σ^3 + 108σ^4 + 81σ^5 243, y(σ) γ(σ) + 27 δ(σ) 243, with δ̃(σ) ≡ (σ² + 2σ³ + 2σ⁴ + 6σ⁵) γ(σ)⁻¹ (mod 9) and a_(k):= [σ^(k)]γ(σ)⁻¹ = (−1)^(k)8^(−k)C(2k, k) ≡ C(2k, k) (mod 9) for all k ≥ 0. From this degree-5 identity we derive the exact middle-term congruence δ̃_(3m + 1) ≡ 3(2m − 1) b_(m − 1) (mod 9) for every m ≥ 1, which vanishes identically whenever m ≢ 1 (mod 3). Consequently, y_(3m + 1) ≡ γ_(3m + 1) (mod 243) unconditionally for every counterexample block m = 3^(t + 1)q^(′) + (3^(t) + 1)/2 (t ≥ 4), fixing the exact valuation triple (3, 4, 3) for all excess-4 blocks m = 243q^(′) + 41 (q^(′) ∈ {0, 1}₃^(*)) and (3, ≥ 5, 3) for all t ≥ 5. A standalone read-only verifier certifies 166/166 exact checks across four identical clean-room runs (SHA-256 ca6b9b78…edca).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-mod-243-closed-form-universal-reproduction-1.0.0.zip |  | `161b1162aa0f504850ed14d1de4203065efd167a049b22a1ef3db5125b522c1b` | [Zenodo](https://zenodo.org/records/25405837/files/exact-mod-243-closed-form-universal-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-mod-243-closed-form-universal.pdf |  | `43b842c4a9600228c1cc428b146fa25fe638c6c24a1de6fe5e283c7ca6c18646` | [Zenodo](https://zenodo.org/records/25405837/files/Jung_2026_exact-mod-243-closed-form-universal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod243_exc4.py` (-ISB, -ISBO): `M284_DT9: [2, 0, 2]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405837](https://doi.org/10.5281/zenodo.25405837) |

## Cite

```bibtex
@misc{jung25405836,
  author = {Jung, Henry Chan},
  title = {Exact Mod-243 Closed Form, Universal Middle-Term Vanishing, and Exact Excess-4 Valuation Law in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405837}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
