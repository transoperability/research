# Refuting Linear Gap Scaling: Global Uniqueness, Exact h^(3/2) Puiseux Expansion, and Rare Split Hub Degrees for the Quartic Switching Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25489545](https://doi.org/10.5281/zenodo.25489545) · [All versions: 10.5281/zenodo.25459019](https://doi.org/10.5281/zenodo.25459019) · [Zenodo record](https://zenodo.org/records/25489545)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, defect ratio unimodality, profile switching, isolated degree-$2$ inclusion, Puiseux expansion, Descartes' rule of signs, exact rational arithmetic

## Abstract

Recent exact work on isolated degree-2 inclusion switching 𝒟₁^((h, c)) = (h, c, c + 1) ↔ 𝒟₂^((h, c)) = (2, h, c, c + 1) proved that the lower switching island vanishes for every hub degree h ≥ 11, leaving an interior quartic gap where r_(h)^((i))(c) ≤ 0 (i ∈ {1, 2}). Because the gap length grew by exactly 4 at each step across h = 9, 10, 11, 12 (8, 12, 16, 20), it was asked whether the gap upper boundary c₊^((i))(h) scales linearly as αh + O(1) for an algebraic constant α. Here we refute linear scaling unconditionally and determine the exact asymptotic law in closed form. First, using Descartes’ rule of signs on the shifted quartics r_(h)^((i))(u + h + 2) expanded at h = t + 11 (t ≥ 0), we prove that the coefficient sign pattern is strictly (−, −, −, +, +) for every integer h ≥ 11 and both i ∈ {1, 2}, establishing that r_(h)^((i))(c) has a unique real root c_(*)^((i))(h) ∈ (h + 2, ∞) and zero secondary islands forever. Second, writing s=√(h), we derive the exact four-term Puiseux expansion c_*^(i)(h)=h^3/2-(1)/(2)h+(9)/(8)h^1/2-(7)/(2)-(625)/(128)h^-1/2+O(h^-1) (i∈1,2),and certify unconditional all-positive and all-negative shifted-polynomial brackets: for all h ≥ 36,h^{3/2}-{1}{2}h+h^{1/2}-4 < c_*^{(i)}(h) < h^{3/2}-{1}{2}h+{9}{8}h^{1/2}-{7}{2}, with the simpler bracketh^{3/2}-{1}{2}h < c_*^{(i)}(h) < h^{3/2} valid for all h ≥ 25. This proves lim_(h → ∞)c₊^((i))(h)/h^(3/2) = 1 and refutes c₊(h) = αh + O(1). Third, since r_(h)⁽¹⁾(c) − r_(h)⁽²⁾(c) = 12(c − 2)(c + 3) > 0, the root separation decays as c_(*)⁽²⁾(h) − c_(*)⁽¹⁾(h) = 6h^(−3/2) + O(h⁻²). Across 8 ≤ h ≤ 2000, there are only six split hub degrees where c₊⁽²⁾(h) = c₊⁽¹⁾(h) + 1: h ∈ {8, 11, 12, 13, 27, 1027}, and zero upper-edge integer ties r_(h)^((i))(c₊^((i))(h)) = 0 occur for 11 ≤ h ≤ 2000.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_refuting-linear-gap-scaling-global-uniqueness.pdf](Jung_2026_refuting-linear-gap-scaling-global-uniqueness.pdf) | 122,223 | `9196d7e9ea9ab0453164468a2e350b1ee51f63c3bb6ac818bc3412f6d68cbbcf` | [Zenodo](https://zenodo.org/records/25489545/files/Jung_2026_refuting-linear-gap-scaling-global-uniqueness.pdf?download=1) |
| refuting-linear-gap-scaling-global-uniqueness-reproduction-1.0.1.zip | 127,851 | `34ac919ee31753696c7f009b4371325183c018d4885043d6845d88b617dd4dcf` | [Zenodo](https://zenodo.org/records/25489545/files/refuting-linear-gap-scaling-global-uniqueness-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h126.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h126.py` (-ISB, -ISBO): `checks=6177 errors=0 STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489545](https://doi.org/10.5281/zenodo.25489545) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25459020](https://doi.org/10.5281/zenodo.25459020) |

## Cite

```bibtex
@misc{jung25459019,
  author = {Jung, Henry Chan},
  title = {Refuting Linear Gap Scaling: Global Uniqueness, Exact h^(3/2) Puiseux Expansion, and Rare Split Hub Degrees for the Quartic Switching Gap},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25489545}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
