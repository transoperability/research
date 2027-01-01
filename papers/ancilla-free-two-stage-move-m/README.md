# Ancilla-Free Two-Stage textttMovem Routing on 2D Grids with Near-Optimal Light-Cone Depth A Technical Note on Open Question 2 of textttSELF-W2-P01-OQ2 (v1.0.0)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25498060](https://doi.org/10.5281/zenodo.25498060) · [All versions: 10.5281/zenodo.25405637](https://doi.org/10.5281/zenodo.25405637) · [Zenodo record](https://zenodo.org/records/25498060)

**Keywords:** quantum Fourier transform, Move\_m transversal, 2D grid routing, midpoint conjugation, controlled depth, light-cone lower bound, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

Two-dimensional nearest-neighbor grids G_(r × c) (m = rc vertices) are the standard planar architecture for quantum register routing, where the physical light-cone lower bound for any Move_(m) transversal rooted at a corner s = (r − 1, c − 1) is ecc_(G_(r × c))(s) = r + c − 2 (2√(m) - 2 for square grids) and the universal binary-controlled doubling lower bound is ⌈log₂m⌉. We prove that composing our ancilla-free parallel midpoint-conjugation hypercube compiler across two orthogonal stages—first along the single edge line y = c − 1 (length r), then simultaneously across all r vertex-disjoint lines x ∈ {0, …, r − 1} (length c)—uses zero ancillas and exactly (r − 1) + r(c − 1) = m − 1 controlled-SWAP gates for every r, c ≥ 2, with binary-controlled depth ⌈log₂r⌉ + ⌈log₂c⌉ (equal to ⌈log₂m⌉ when r = 2^(d₁), c = 2^(d₂), and at most ⌈log₂m⌉ + 1 in general). For power-of-two dimensions r = 2^(d₁), c = 2^(d₂), the total parallel grid-edge swap depth is exactly (r + c − 2) + (d₁ + d₂ − 2)—only log₂m − 2 uncontrolled layers above the physical light-cone bound—and the total grid-edge swap count is (d₂ − 1)rc + d₁r + 1. Consequently, on any rectangular power-of-two grid (r = 2^(d₁) > c = 2^(d₂)), routing along the longer side first leaves depth, controlled depth, and CSWAP count unchanged while strictly saving (d₁ − d₂)rc − (d₁r − d₂c) > 0 uncontrolled grid-edge swaps. (For general r > c, the saving can be zero or negative; for example, 4 × 3 uses 21 swaps long-side-first versus 19 reversed.) Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and 521/521 target routes across power-of-two and general grids (141/141 checks, dual-mode zero diff, and negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ancilla-free-two-stage-move-m-reproduction-1.0.1.zip | 99,078 | `8af9d861d67c4fa5dd07a28323b3c5a2ed8ebb37d5aa8c805bb5f143af09c132` | [Zenodo](https://zenodo.org/records/25498060/files/ancilla-free-two-stage-move-m-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_ancilla-free-two-stage-move-m.pdf](Jung_2026_ancilla-free-two-stage-move-m.pdf) | 91,727 | `00e27e660580f934e304a0afa17ff5d068efe2dfb2dddc2acfaf810d7590e9fe` | [Zenodo](https://zenodo.org/records/25498060/files/Jung_2026_ancilla-free-two-stage-move-m.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq3.py` (-ISB, -ISBO): `SUMMARY passed=141 failed=0 routes=521`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25498060](https://doi.org/10.5281/zenodo.25498060) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405638](https://doi.org/10.5281/zenodo.25405638) |

## Cite

```bibtex
@misc{jung25405637,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Two-Stage textttMovem Routing on 2D Grids with Near-Optimal Light-Cone Depth A Technical Note on Open Question 2 of textttSELF-W2-P01-OQ2 (v1.0.0)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25498060}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
