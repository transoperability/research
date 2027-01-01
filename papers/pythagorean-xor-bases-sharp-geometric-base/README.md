# Pythagorean XOR Bases and Sharp Geometric Base Threshold in Optimal LLL

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25836988](https://doi.org/10.5281/zenodo.25836988) · [All versions: 10.5281/zenodo.25819780](https://doi.org/10.5281/zenodo.25819780) · [Zenodo record](https://zenodo.org/records/25836988)

**Keywords:** optimal LLL, lattice basis reduction, Pythagorean XOR basis, indecisive gnome sort, geometric base threshold, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In December 2026, Yi-Lin Hung (ePrint 2026/3400) and Curtis Bright (arXiv:2612.40935v1) independently proved that optimal LLL lattice basis reduction (δ = 1) requires exponentially many swaps (Θ(2^(n/2))), resolving Lenstra’s 2001 question. Building strictly on their constructions, we establish five scoped results: (1) in an abstract upper-triangular Boolean oracle generalization of Bright’s indecisive gnome sort (not a real-LLL swap bound), exhaustive search yields maximum real-block multiplicities R(1..4) = (1, 2, 3, 4) and, for B = 1, …, 7, stacked k = 3 XOR swap counts T_(XOR)(3B) = 3^(B + 2) − (3B² + 11B + 9) (conjectured for all B, which would give Θ(3^(n/3))); (2) within that k = 3 oracle model, all 48 three-run drivers out of 32,768 pairs fail linear separability via an exact Farkas contradiction; (3) in real unmodified exact-rational Optimal LLL (δ = 1), an explicit Pythagorean-norm (2K, K, ±2K) XOR block executes 38 swaps at n = 6 (vs. Bright’s 31), and stacking one block above Bright’s compressed r = 4 tower yields, for n = 5, 7 (m = 1, 2), exactly 21 and 64 swaps, equal to T_(hyb)(2m + 3) = 30 ⋅ 2^(m) − (2m² + 11m + 26) and strictly above Bright (20 ⋅ 2^(m) − (6m + 16)) and Hung (20 ⋅ 2^(m) − (2m² + 11m + 19)); that this formula holds for all odd n = 2m + 3 with O(n)-bit entries, giving a 1.5× leading factor, is conjectured; (4) within Bright’s alternating-parity dominance family, the dominance inequality holds exactly when r>2+√(3); at r = 3 it fails and exact LLL performs C(n, 2) swaps for the tested even sizes n = 4, 6, 8, while r = 4, the smallest integer base above 2+√(3), keeps Bright’s full swap counts (8, 31, 90) for n = 4, 6, 8 with entry bitlength 21, 27, 33 against 26, 34, 42 for Bright’s r = 8 (19–21% fewer bits at these sizes; the leading coefficient is 2n against 3n bits); (5) on the specific compressed r = 4, n = 6 basis, Lovász slack δ = 1 − ε drops swaps from 31 (ε ≤ 10⁻⁸) to 18 (ε = 10⁻⁷) and 9 (ε = 10⁻⁶).

Open question. Open problems. (1) Can arbitrarily many (B = Ω(n)) stacked XOR blocks—or active size reductions allowing |μ| > 1/2—be realized in real Optimal LLL (δ = 1) with poly (n)-bit entries to surpass Θ(2^(n/2)) asymptotically? (2) Does every abstract upper-triangular Boolean oracle satisfy R(k) ≤ 3^(k/3) for all k ≥ 1? (3) Prove the formulas for T_(XOR)(3B) and T_(hyb)(2m + 3) for all B and m.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pythagorean-xor-bases-sharp-geometric-base-reproduction-1.0.2.zip |  | `6dfcfcadf57805e06fc29adf9589c07e67afb0cc199fbb07d263357893e56184` | [Zenodo](https://zenodo.org/records/25836988/files/pythagorean-xor-bases-sharp-geometric-base-reproduction-1.0.2.zip?download=1) |
| Jung_2026_pythagorean-xor-bases-sharp-geometric-base.pdf |  | `72084a5730949894c0d1dbc276f82015dfc7116ed2e857a672473379823fc045` | [Zenodo](https://zenodo.org/records/25836988/files/Jung_2026_pythagorean-xor-bases-sharp-geometric-base.pdf?download=1) |

## Machine check before release

- `Bright2612_40935.lean`: `'Bright2612_40935.t16_moon_moser_base_strictly_beats_sqrt2' depends on axioms: [propext, Quot.sound]`
- `verify_bright_2612_40935.c` (-O0, -O3): `ALL_5_PARTS_VERIFIED PASS`
- `verify_bright_2612_40935.py` (-ISB, -ISBO): `ALL_5_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25836988](https://doi.org/10.5281/zenodo.25836988) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831279](https://doi.org/10.5281/zenodo.25831279) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819781](https://doi.org/10.5281/zenodo.25819781) |

## Cite

```bibtex
@misc{jung25819780,
  author = {Jung, Henry Chan},
  title = {Pythagorean XOR Bases and Sharp Geometric Base Threshold in Optimal LLL},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25836988}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
