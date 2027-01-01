# Center-Rooted Two-Stage Move_m Routing on 2D Grids with Halved Light-Cone Depth

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405663](https://doi.org/10.5281/zenodo.25405663) · [All versions: 10.5281/zenodo.25405662](https://doi.org/10.5281/zenodo.25405662) · [Zenodo record](https://zenodo.org/records/25405663)

**Keywords:** quantum Fourier transform, Move\_m transversal, 2D grid routing, center-rooted routing, midpoint conjugation, controlled depth, light-cone lower bound, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

Moving the distinguished source vertex of a Move_(m) transversal from a corner s = (r − 1, c − 1) to the center s = (2^(d₁ − 1), 2^(d₂ − 1)) of a 2D nearest-neighbor grid G_(r × c) (m = rc, d₁ = ⌈log₂r⌉, d₂ = ⌈log₂c⌉) halves the physical light-cone lower bound from r + c − 2 to (r + c)/2 (from 2√(m) - 2 to √(m) on square power-of-two grids). We prove that a single zero-conjugation adjacent split edge at step 0 partitions any 1D path P_(m) into two strictly vertex-disjoint half-paths routed simultaneously in parallel by our corner-rooted midpoint-conjugation compiler (SELF-W2-P01-OQ2), achieving exact CSWAP count m − 1, optimal binary-controlled depth ⌈log₂m⌉, total parallel adjacent-swap depth m/2 + d − 2 (for m = 2^(d) ≥ 4; depth 1 for m = 2), and adjacent-swap count (d − 2)m + 3—saving exactly m − 2 swaps relative to corner-rooted 1D routing. Composing this centered 1D primitive across Stage 1 (the center line y = s_(y)) and Stage 2 (all r disjoint vertical lines simultaneously) gives an ancilla-free 2D grid circuit with exact CSWAP count m − 1, exact controlled depth d₁ + d₂ (optimal log₂m for powers of two, at most ⌈log₂m⌉ + 1 in general), total parallel depth (r + c)/2 + (d₁ + d₂ − 4) for r = 2^(d₁) ≥ 4, c = 2^(d₂) ≥ 4 (only log₂m − 4 uncontrolled layers above the halved light cone, hitting the exact light-cone bound 4 on G_(4 × 4)), and total grid-edge swap count (d₂ − 2)rc + (d₁ + 1)r + 3. Compared to corner-rooted 2D routing, centering saves exactly r(c − 1) − 2 swaps. Moreover, long-side-first routing (r > c) exhibits a unique exact tie on G_(4 × 2) (7 vs. 7 swaps) and strictly saves (d₁ − d₂)rc − (d₁ + 1)r + (d₂ + 1)c > 0 swaps on every other rectangular power-of-two grid. Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and 521/521 simulated 2D routes across power-of-two and general grids (189/189 checks, dual-mode zero diff, and negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| center-rooted-two-stage-move-m-reproduction-1.0.0.zip | 125,854 | `f918340662526a87ad1f6ba5fb2b10f98a162168c4c38c1cd7457ebb09f0b2ae` | [Zenodo](https://zenodo.org/records/25405663/files/center-rooted-two-stage-move-m-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_center-rooted-two-stage-move-m.pdf](Jung_2026_center-rooted-two-stage-move-m.pdf) | 116,603 | `37a09a996890da9f50fa9c0d4e6ef0d396f8a4b99804993edca762adabdf226e` | [Zenodo](https://zenodo.org/records/25405663/files/Jung_2026_center-rooted-two-stage-move-m.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq4.py` (-ISB, -ISBO): `SUMMARY passed=189 failed=0 routes=521`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405663](https://doi.org/10.5281/zenodo.25405663) |

## Cite

```bibtex
@misc{jung25405662,
  author = {Jung, Henry Chan},
  title = {Center-Rooted Two-Stage Move_m Routing on 2D Grids with Halved Light-Cone Depth},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405663}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
