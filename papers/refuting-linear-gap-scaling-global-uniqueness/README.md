# Puiseux Expansion and Global Uniqueness for the Quartic Switching Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25818531](https://doi.org/10.5281/zenodo.25818531) · [All versions: 10.5281/zenodo.25459019](https://doi.org/10.5281/zenodo.25459019) · [Zenodo record](https://zenodo.org/records/25818531)

**Keywords:** defect ratio unimodality, profile switching, isolated degree-2 inclusion, Puiseux expansion, Descartes' rule of signs, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, isolated degree-$2$ inclusion

## Abstract

Earlier exact work on isolated degree-2 inclusion switching 𝒟₁^((h, c)) = (h, c, c + 1) ↔ 𝒟₂^((h, c)) = (2, h, c, c + 1) proved that the lower switching island vanishes for every hub degree h ≥ 11, leaving an interior quartic gap where r_(h)^((i))(c) ≤ 0 (i ∈ {1, 2}). Because the gap length grew linearly across the first few hub degrees, it was asked whether the upper edge c₊^((i))(h) = max {c ∈ I_(h)^((i)): r_(h)^((i))(c) ≤ 0} scales as αh + O(1). Here we refute linear scaling and prove the exact asymptotic law. First, applying Descartes’ rule of signs to r_(h)^((i))(u + h + 2) shifted at h = t + 11 (t ≥ 0), we prove that the coefficient sign pattern is strictly (−, −, −, +, +) for every integer h ≥ 11 and both i ∈ {1, 2}, establishing a unique real root c_(*)^((i))(h) ∈ (h + 2, ∞) with zero secondary islands (). Second, we derive the exact five-term Puiseux expansion in s=√(h) and certify an unconditional O(h⁻¹) shifted-polynomial bracket for every h ≥ 11 (extending to a certified six-term ±20/h^(3/2) bracket for h ≥ 11 and profile-split seven-term ±30/h² and eight-term ±100/h^(5/2) brackets for h ≥ 16), together with simpler two-sided bounds (). This yields lim_(h → ∞)c₊^((i))(h)/h^(3/2) = 1 and refutes linear scaling. Third, a mean-value-theorem bound on the certified bracket proves that the root separation decays as c_(*)⁽²⁾(h) − c_(*)⁽¹⁾(h) = 6h^(−3/2) + 6h⁻² + O(h^(−5/2)) (Corollary). On the tested range 8 ≤ h ≤ 1000000, exact arithmetic finds precisely six split hub degrees where c₊⁽²⁾(h) = c₊⁽¹⁾(h) + 1 and zero upper-edge integer ties for 11 ≤ h ≤ 1000000.

Open question. Is h = 1027 the largest split hub degree (c₊⁽²⁾(h) = c₊⁽¹⁾(h) + 1), or does a split exist for some h > 1000000? (Because ∑_h=11^∞ h^-3/2<∞, a Borel–Cantelli heuristic [cited in the paper] predicts only finitely many splits overall.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_refuting-linear-gap-scaling-global-uniqueness.pdf |  | `76aa5b0b4c2110a36d74ca8716349668f9507ec6682308676cce631a67a4a51e` | [Zenodo](https://zenodo.org/records/25818531/files/Jung_2026_refuting-linear-gap-scaling-global-uniqueness.pdf?download=1) |
| refuting-linear-gap-scaling-global-uniqueness-reproduction-1.0.9.zip |  | `cf7cee0921bf1e58bbee41c6200a2fe084b0d03e91f8b7c81c46228eb5fd9f83` | [Zenodo](https://zenodo.org/records/25818531/files/refuting-linear-gap-scaling-global-uniqueness-reproduction-1.0.9.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h126.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h126.py` (-ISB, -ISBO): `checks=60241 errors=0 STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-31 | [10.5281/zenodo.25818531](https://doi.org/10.5281/zenodo.25818531) |
| 1.0.8 | 2026-12-31 | [10.5281/zenodo.25804360](https://doi.org/10.5281/zenodo.25804360) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25797064](https://doi.org/10.5281/zenodo.25797064) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25789195](https://doi.org/10.5281/zenodo.25789195) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25782016](https://doi.org/10.5281/zenodo.25782016) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25776121](https://doi.org/10.5281/zenodo.25776121) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25773060](https://doi.org/10.5281/zenodo.25773060) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489545](https://doi.org/10.5281/zenodo.25489545) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25459020](https://doi.org/10.5281/zenodo.25459020) |

## Cite

```bibtex
@misc{jung25459019,
  author = {Jung, Henry Chan},
  title = {Puiseux Expansion and Global Uniqueness for the Quartic Switching Gap},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818531}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
