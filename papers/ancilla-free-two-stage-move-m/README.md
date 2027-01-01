# Ancilla-Free Two-Stage Movem Routing on 2D Grids with Near-Optimal Light-Cone Depth A Technical Note on 2D Two-Stage Grid Routing (v1.0.4)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25790359](https://doi.org/10.5281/zenodo.25790359) · [All versions: 10.5281/zenodo.25405637](https://doi.org/10.5281/zenodo.25405637) · [Zenodo record](https://zenodo.org/records/25790359)

**Keywords:** quantum Fourier transform, Move-m transversal, 2D grid routing, midpoint conjugation, controlled depth, light-cone lower bound, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

Two-dimensional nearest-neighbor grids G_(r × c) (m = rc vertices) are the standard planar architecture for quantum register routing, where the physical light-cone lower bound for any Move_(m) transversal rooted at a corner s = (r − 1, c − 1) is ecc_(G_(r × c))(s) = r + c − 2 (2√(m) - 2 for square grids) and the universal binary-controlled doubling lower bound is ⌈log₂m⌉. We prove that composing our ancilla-free parallel midpoint-conjugation hypercube compiler across two orthogonal stages—first along the single edge line y = c − 1 (length r), then simultaneously across all r vertex-disjoint lines x ∈ {0, …, r − 1} (length c)—uses zero ancillas and exactly (r − 1) + r(c − 1) = m − 1 controlled-SWAP gates for every r, c ≥ 2, with binary-controlled depth ⌈log₂r⌉ + ⌈log₂c⌉ (equal to ⌈log₂m⌉ when r = 2^(d₁), c = 2^(d₂), and at most ⌈log₂m⌉ + 1 in general). For power-of-two dimensions r = 2^(d₁), c = 2^(d₂), the total parallel grid-edge swap depth is exactly (r + c − 2) + (d₁ + d₂ − 2)—only log₂m − 2 uncontrolled layers above the physical light-cone bound—and the total grid-edge swap count is (d₂ − 1)rc + d₁r + 1. Consequently, on any rectangular power-of-two grid (r = 2^(d₁) > c = 2^(d₂)), routing along the longer side first leaves depth, controlled depth, and CSWAP count unchanged while strictly saving (d₁ − d₂)rc − (d₁r − d₂c) > 0 uncontrolled grid-edge swaps. (For general r > c, the saving can be zero or negative: writing g(n) for the total swap count of the 1D midpoint-conjugation circuit on a path with n vertices, the two-stage count is G(r, c) = g(r) + r g(c) with g(3) = 4 and g(4) = 5, so 4 × 3 uses g(4) + 4g(3) = 21 swaps long-side-first versus g(3) + 3g(4) = 19 reversed.) Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and 521/521 target routes across power-of-two and general grids (206/206 checks, including the g(n) closed form, table, 131 non-strict-win pairs, and 3 exact ties; dual-mode zero diff and negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ancilla-free-two-stage-move-m-reproduction-1.0.4.zip |  | `9fa27ddf48b54810047cfbf0e2328adf1e24a068d962fb83378122237465be46` | [Zenodo](https://zenodo.org/records/25790359/files/ancilla-free-two-stage-move-m-reproduction-1.0.4.zip?download=1) |
| Jung_2026_ancilla-free-two-stage-move-m.pdf |  | `4744c096ad53b5e2a885f2d1d988db1df2f6fecdfd1e087824648f337e773db6` | [Zenodo](https://zenodo.org/records/25790359/files/Jung_2026_ancilla-free-two-stage-move-m.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq3.py` (-ISB, -ISBO): `SUMMARY passed=206 failed=0 routes=521`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25790359](https://doi.org/10.5281/zenodo.25790359) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25776083](https://doi.org/10.5281/zenodo.25776083) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672138](https://doi.org/10.5281/zenodo.25672138) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25498060](https://doi.org/10.5281/zenodo.25498060) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405638](https://doi.org/10.5281/zenodo.25405638) |

## Cite

```bibtex
@misc{jung25405637,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Two-Stage Movem Routing on 2D Grids with Near-Optimal Light-Cone Depth A Technical Note on 2D Two-Stage Grid Routing (v1.0.4)},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25790359}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
