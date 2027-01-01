# Quadratic Horizon for Exact Binary LCP–LCD Gaps via Odd Cliques

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25877679](https://doi.org/10.5281/zenodo.25877679) · [All versions: 10.5281/zenodo.25732693](https://doi.org/10.5281/zenodo.25732693) · [Zenodo record](https://zenodo.org/records/25877679)

**Keywords:** binary linear codes, LCD codes, LCP of codes, distance gap, Kirchhoff matrix-tree theorem, Max-Cut, odd cliques, simplex deletion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ting Zheng (arXiv:2612.40561v1, 2026) established the exact binary linear complementary pair (LCP) security parameter d_(LCP)(n, k) = d_(lin)(n, k) = B − τ(ℓ) and optimal linear complementary dual (LCD) distance d_(LCD)(n, k) = B − ρ(k + 2ℓ) for n = s(2^(k) − 1) − ℓ across the linear deficit range 1 − k ≤ ℓ ≤ min {⌊3k/2⌋, 2^(k − 1) − 2}, proved the upper bound d_(LCD) ≤ B − ρ(k + 2ℓ) for all ℓ ≥ 0 with n ≥ k, and bracketed the gap Δ(2^(k) − 2^(r), k) between ρ(k − 2) and ρ(k). Combining Zheng’s simplex Gram vanishing with classical Kirchhoff matrix-tree parity and classical Max-Cut, we study reduced incidence matrices M_(G) of simple graphs G deleted from simplex copies. For the odd complete graph E_(t) = K_(2t + 1) (p = 2t, ℓ = t(2t + 1)), M_(K_(2t + 1))M_(K_(2t + 1))^(T) = J_(2t) − I_(2t) is self-inverse over 𝔽₂ and achieves zero-waste attainment MaxCut(K_(2t + 1)) = t(t + 1) = ρ(p + 2ℓ) for every t ≥ 1. For every k ≥ 6 and s ≥ 1, direct sums E_(t) ⊕ W extend constructive tightness to Zheng’s upper bound from ⌊3k/2⌋ to U_(single)(k) = k²/8 + O(k), while a binary-support triangular refinement of Zheng’s Lemma 3 criterion preserves d_(LCP) = d_(lin) = B − τ(ℓ) on [0, U_(single)(k)]. Consequently, we resolve the sole remaining undecided r = 4 cell (k = 9, n = 496, [496, 9,246], Δ = 2), all six remaining r = 5 cells with k ≥ 10, and every undecided pair with k ≥ 6, 2 ≤ r ≤ k − 2, k mod 8 ∉ {0, 3, 6, 7} satisfying 2^(r) − 1 ≤ U_(single)(k). Finally, we locate the sharpness boundary of Zheng’s Corollary 1 bound on the complement-of-SPC family S_(2t) C_(2t + 1): exact for t ∈ {2, 3, 4} and strictly looser for every t ≥ 5 (510 > 509 at t = 5).

Open question. (1) Does Δ(2^(k) − 2^(r), k) = ρ(k − 2) persist in the undecided endpoint regime of Zheng’s Theorem 4 (k mod 8 ∈ {1, 2, 4, 5})? The first undecided cell is (k = 9, r = 5, n = 480) (where 2^(r) − 1 = 31 < 45 = C(10, 2)); the exponential regime 2^(r) − 1 > C(k + 1, 2) begins at r = 6 for k = 9. (2) Does an unbounded LCP–LCD gap occur at rates bounded away from zero (second half of Zheng’s Section VIII conclusion)? (3) Does the multi-block consecutive ceiling satisfy U_(multi)(k) ∼ k²/4, or where … Start here. Reproduce the closest resolved boundary codes first via python3 -I -B -W error verify_lcp_lcd_bounds.py (checking LCD_496_9_246 and LCD_992_10_494), then run the negative-control suite with --negative 2 before searching (k = 9, r = 5, n = 480).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_quadratic-horizon-exact-binary-lcp-lcd.pdf](Jung_2026_quadratic-horizon-exact-binary-lcp-lcd.pdf) | 140,146 | `6f1b81a469fdc173f4a512d333b8507a91f12ee9b5b3be85ad61dacffb8042e7` | [Zenodo](https://zenodo.org/records/25877679/files/Jung_2026_quadratic-horizon-exact-binary-lcp-lcd.pdf?download=1) |
| quadratic-horizon-exact-binary-lcp-lcd-reproduction-1.0.3.zip | 168,883 | `1a23ab14c3fc3c711468715ca251a831366c2e89d836c8b3859a006d3c3a27f3` | [Zenodo](https://zenodo.org/records/25877679/files/quadratic-horizon-exact-binary-lcp-lcd-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `lcp-lcd-quadratic-horizon-1.0.3.tex`, `lcp_lcd_quadratic_bounds.lean`, `verify_lcp_lcd_bounds.c`, `verify_lcp_lcd_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `lcp_lcd_quadratic_bounds.lean`: `'LcpLcdQuadraticBounds.t16_cayley_parity_dichotomy' depends on axioms: [propext, Quot.sound]`
- `verify_lcp_lcd_bounds.c` (-O0, -O3): `ALL_4_PARTS_VERIFIED PASS`
- `verify_lcp_lcd_bounds.py` (-ISB, -ISBO): `ALL_5_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25877679](https://doi.org/10.5281/zenodo.25877679) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25745273](https://doi.org/10.5281/zenodo.25745273) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25737366](https://doi.org/10.5281/zenodo.25737366) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732694](https://doi.org/10.5281/zenodo.25732694) |

## Cite

```bibtex
@misc{jung25732693,
  author = {Jung, Henry Chan},
  title = {Quadratic Horizon for Exact Binary LCP–LCD Gaps via Odd Cliques},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25877679}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
