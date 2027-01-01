# Center-Rooted Two-Stage Movem Routing on Power-of-Two 2D Grids Exact Depth, Controlled Depth, and Swap Asymmetry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25828554](https://doi.org/10.5281/zenodo.25828554) · [All versions: 10.5281/zenodo.25405662](https://doi.org/10.5281/zenodo.25405662) · [Zenodo record](https://zenodo.org/records/25828554)

**Keywords:** quantum Fourier transform, Move-m transversal, 2D grid routing, center-rooted routing, midpoint conjugation, controlled depth, light-cone lower bound, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

For power-of-two sides r = 2^(d₁), c = 2^(d₂) (m = rc), moving the distinguished source vertex of a Move_(m) transversal from the corner (r − 1, c − 1) of the 2D nearest-neighbor grid G_(r × c) to the center (r/2, c/2) changes the physical light-cone lower bound from r + c − 2 to (r + c)/2, which is smaller whenever rc > 4 (from 2√(m)-2 to √(m) on square grids). For general r, c ≥ 2 the circuit below is rooted at (2^(d₁ − 1), 2^(d₂ − 1)), d₁ = ⌈log₂r⌉, d₂ = ⌈log₂c⌉, which need not be central. We prove that a single zero-conjugation adjacent split edge at step 0 partitions any 1D path P_(m) into two strictly vertex-disjoint half-paths routed simultaneously in parallel by our corner-rooted midpoint-conjugation compiler, achieving exact CSWAP count m − 1, optimal binary-controlled depth ⌈log₂m⌉, total parallel adjacent-swap depth m/2 + d − 2 (for m = 2^(d) ≥ 4; depth 1 for m = 2), and adjacent-swap count (d − 2)m + 3—saving exactly m − 2 swaps relative to corner-rooted 1D routing. Composing this centered 1D primitive across Stage 1 (the center line y = s_(y)) and Stage 2 (all r disjoint vertical lines simultaneously) gives an ancilla-free 2D grid circuit with exact CSWAP count m − 1, exact controlled depth d₁ + d₂ (optimal log₂m for powers of two, at most ⌈log₂m⌉ + 1 in general), total parallel depth (r + c)/2 + (d₁ + d₂ − 4) for r = 2^(d₁) ≥ 4, c = 2^(d₂) ≥ 4 (adding only log₂m − 4 depth units above the halved light cone, hitting the exact light-cone bound 4 on G_(4 × 4)), and total grid-edge swap count (d₂ − 2)rc + (d₁ + 1)r + 3. Compared to corner-rooted 2D routing, centering saves exactly r(c − 1) − 2 swaps. Moreover, long-side-first routing (r > c) exhibits a unique exact tie on G_(4 × 2) (7 vs. 7 swaps) and strictly saves (d₁ − d₂)rc − (d₁ + 1)r + (d₂ + 1)c > 0 swaps on every other rectangular power-of-two grid. We also record exact closed-form recurrences for arbitrary r, c ≥ 2 (Corollary), showing that long-side-first routing can reverse on non-power-of-two grids (e.g. 43 vs. 41 swaps on G_(6 × 5)). Pure-integer Python verification (sys only; zero floats, divisions, or asserts; strict CLI validation) confirms all formulas, simulates all target pairs on the tested grids with m ≤ 64 (521/521 routes, 189/189 checks, dual-mode zero diff, negative control exit status 1, invalid CLI exit status 2; larger table rows 16 × 8 and 16 × 16 are formula evaluations), and independently verifies 1D centered routing across all m = 2, …, 129 (128/128 sizes, 8,384/8,384 routes).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| center-rooted-two-stage-move-m-reproduction-1.0.3.zip |  | `681ec891a70635a9f2f44945e57ea1283a981bd7bc9b228eafcc36d7d08e1276` | [Zenodo](https://zenodo.org/records/25828554/files/center-rooted-two-stage-move-m-reproduction-1.0.3.zip?download=1) |
| Jung_2026_center-rooted-two-stage-move-m.pdf |  | `9209cf3cc6ebd71dc693e7363301d2d5e82b19dc75e9206e3368224c2f8a1f04` | [Zenodo](https://zenodo.org/records/25828554/files/Jung_2026_center-rooted-two-stage-move-m.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_1d_129.py` (-ISB, -ISBO): `SUMMARY_1D_129 passed=128 failed=0 routes=8384`
- `verify_self_w2_p01_oq4.py` (-ISB, -ISBO): `SUMMARY passed=189 failed=0 routes=521`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25828554](https://doi.org/10.5281/zenodo.25828554) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675897](https://doi.org/10.5281/zenodo.25675897) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25670626](https://doi.org/10.5281/zenodo.25670626) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405663](https://doi.org/10.5281/zenodo.25405663) |

## Cite

```bibtex
@misc{jung25405662,
  author = {Jung, Henry Chan},
  title = {Center-Rooted Two-Stage Movem Routing on Power-of-Two 2D Grids Exact Depth, Controlled Depth, and Swap Asymmetry},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25828554}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
