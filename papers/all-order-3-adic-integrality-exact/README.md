# All-Order 3-Adic Integrality, Exact 2-Adic Coupling, Mod-8 Periodicity, and a 3-Adic Kummer Law for the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25404820](https://doi.org/10.5281/zenodo.25404820) · [All versions: 10.5281/zenodo.25404819](https://doi.org/10.5281/zenodo.25404819) · [Zenodo record](https://zenodo.org/records/25404820)

**Keywords:** Luce model, mixture of Luce models, odd cycles, Laurent expansion, 2-adic valuation, 3-adic valuation, Kummer theorem, Hensel lifting, quadratic field, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the odd-cycle Luce-mixture trisecant curve W_*(v) = v r(1/v)^2 = ∑_k=0^∞ c_k v^1-k over Q(√(6)) arising from Suleymanov (2026), our preceding note proved that every coefficient r_k = r_k^(a) + r_k^(b)√(6) and c_k = c_k^(a) + c_k^(b)√(6) belongs to Z[(1)/(6),√(6)], and conjectured exact 2-adic valuation laws together with 3-adic lower bounds v₃(r_(k)^((a))), v₃(c_(k)^((a))) ≥ 0 and v₃(r_(k)^((b))), v₃(c_(k)^((b))) ≥ −k for all k ≥ 0. Here we make two unconditional advances and uncover three new arithmetic laws. First, using ramified 3-adic Hensel lifting with uniformizer π = √(6) on the q-free polynomial equation F(r, a, b, 3σ) = 0, we prove unconditionally for all k ≥ 0 that r(3σ) ∈ r_0 + √(6) σ Z_3[√(6)][[σ]], establishing v₃(r_(k)^((a))), v₃(c_(k)^((a))) ≥ −k + 1 (k ≥ 1) and the sharp bounds v₃(r_(k)^((b))), v₃(c_(k)^((b))) ≥ −k (k ≥ 0). Second, by binary digit-sum subadditivity s₂(i) + s₂(k − i) ≥ s₂(k) and the strict ultrametric inequality, we prove that the conjectured 2-adic formulas for r_(k)^((a)) and r_(k)^((b)) unconditionally imply v₂(c_(k)^((b))) = −(4k − s₂(k) − 2) for all k ≥ 1. Third, pushing the exact pure- recursion to N = 40 (0 ≤ k ≤ 39,591/591 checks, SHA-256 ac3f0bad…a0121), we discover (i) all four auxiliary radical 2-adic laws (a_(k)^((a)), a_(k)^((b)), q_(k)^((a)), q_(k)^((b))), giving an 8/8 slope hierarchy {1, 2, 3, 4}, (ii) two exact mod-8 period-4 congruences, including 16^(k)c_(k)^((b))/(4C(2k, k)) ≡ 2k + 1 (mod 8) (39/39), and (iii) an exact 3-adic Kummer law v₃(r_(k)^((b))) = −k + v₃C(2⌊k/3⌋, ⌊k/3⌋) (39/39, zero exceptions), matched by v₃(c_(k)^((b))) at 38/39 indices with a lone extra cancellation at k = 16 (−13 vs. −14).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| all-order-3-adic-integrality-exact-reproduction-1.0.0.zip |  | `f019d4b9ad0c8b5843e1b061d56469d405d94090301e15a9e9dae6082890c22e` | [Zenodo](https://zenodo.org/records/25404820/files/all-order-3-adic-integrality-exact-reproduction-1.0.0.zip?download=1) |
| Jung_2026_all-order-3-adic-integrality-exact.pdf |  | `73c0541faa5599a7056a3d645edc12fbc8176b27969d202bcc1c9503214636d5` | [Zenodo](https://zenodo.org/records/25404820/files/Jung_2026_all-order-3-adic-integrality-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_adic_laws.py` (-ISB, -ISBO): `V2_Q39_B=-74`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404820](https://doi.org/10.5281/zenodo.25404820) |

## Cite

```bibtex
@misc{jung25404819,
  author = {Jung, Henry Chan},
  title = {All-Order 3-Adic Integrality, Exact 2-Adic Coupling, Mod-8 Periodicity, and a 3-Adic Kummer Law for the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404820}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
