# Which Crossing Swaps of Odd Pretzel Sums Give a Trapezoidal Difference? A Seifert-Matrix Model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25808971](https://doi.org/10.5281/zenodo.25808971) · [All versions: 10.5281/zenodo.25643446](https://doi.org/10.5281/zenodo.25643446) · [Zenodo record](https://zenodo.org/records/25808971)

**Keywords:** Alexander polynomial, Fox trapezoidal conjecture, Murasugi sum, pretzel link, alternating 3-braid, Seifert matrix, Chebyshev polynomial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the crossing-swap mechanism proposed by Cimasoni, Ferretti, Harper, Kohli, and Tahar (arXiv:2612.39215v1, Conjecture 1.5 / Conjecture 3.10) for proving the Fox trapezoidal conjecture via Murasugi sums of alternating links. Our main new contribution analyzes length-3 Murasugi sums of two odd three-strand pretzel links P(p₁, p₂, p₃) and P(q_1,q_2,q_3) within an explicit 4 × 4 Seifert-matrix model calibrated against the published examples (including Borromean rings and L10a140). We prove that each of the six rank-one crossing swaps changes the absolute Alexander polynomial by d₁t⁻¹ + d₂ + d₁t, where d₁ = (N_(k) + 2)/4, d₂ = N_(k)/2, and each N_(k) is an explicit bilinear form satisfying N_(k) ≡ 2 (mod 4). Consequently, a swap produces a trapezoidal difference if and only if N_(k) ≥ 2, and a strict-maximum argument on (p₁, p₂, p₃) guarantees that at least four of the six swaps succeed for every choice of positive odd parameters (sharp at L10a140). For L10a140 = 5_2 * 5_2 (Example 3.17 of arXiv:2612.39215v1), the model yields N = (6, 6, −2, 6, 6, −2), pinpointing the two failing swaps (10₃₃, difference −1) and the four succeeding swaps (difference 2t⁻¹ + 3 + 2t). We also prove a determinant-level pairing argument in arbitrary genus (conditional on acuteness) showing that at least four of the six swaps decrease the determinant D(1) = |Δ_(L)(−1)| (matching the bound of(3) and sharp at L10a140), and situate explicit Chebyshev and q-integer closed forms for alternating 3-braid closures alongside prior work in AlSukaiti–Chbili (arXiv:2303.11398), Alrefai–Chbili (Int. J. Math. 32 (2021) 2150002), and the unrefereed public draft Instanton31/fox-trapezoidal-conjecture (16 December 2026).

Open question. (a) Derive geometrically that the model matrices V(p, q; A₃) and A⁽¹⁾, …, A⁽⁶⁾ are the actual Seifert matrices of the standard pretzel Murasugi-sum diagram and its six type II crossing swaps. (b) Prove (or refute) the acuteness hypothesis of Proposition (in the paper) for arbitrary-genus special alternating summands (the t = 1 determinant decrease now follows from acuteness alone), and extend it from t = 1 to all coefficients of |Δ_(L)(t)|. (c) Prove flype-rigidity / minimality of cpx (L) on … Start here. Verify the diagrammatic orientation and Seifert-surface cycle basis connecting P(p_1,p_2,p_3) * P(q_1,q_2,q_3) to (in the paper)– (in the paper) on the smallest nontrivial case L10a140 = 5_2 * 5_2, checking which geometric crossing swaps …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pretzel-murasugi-swap-trapezoidal-reproduction-1.0.7.zip |  | `cc892129638a7fdaf36c923001e6e9db92ab4f95a87fd38ff14a4130f8751abb` | [Zenodo](https://zenodo.org/records/25808971/files/pretzel-murasugi-swap-trapezoidal-reproduction-1.0.7.zip?download=1) |
| Jung_2026_pretzel-murasugi-swap-trapezoidal.pdf |  | `923626128d9dd84542c017e6b1797ae99cc1a026fedb2ceec122cfeb76cbe86a` | [Zenodo](https://zenodo.org/records/25808971/files/Jung_2026_pretzel-murasugi-swap-trapezoidal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `pretzel-murasugi-swap-trapezoidal-1.0.2`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SwapTrapezoidal.lean`: `'SwapTrapezoidal.T10_pretzel3_three_good_swaps_and_L10a140' depends on axioms: [propext, Quot.sound]`
- `verify_swap_trapezoidal.c` (-O0, -O3): `TRACE_DIGEST_64=98231525ba4d6a1a`
- `independent_check.py` (-ISB, -ISBO): `PROP51_>=4_POSITIVE_EXCESS(random acute)=3000/3000`
- `verify_det_identity.py` (-ISB, -ISBO): `PRETZEL_Q_PLUS_DS_EQ_N_PLUS_1_SWAPS=24576/24576`
- `verify_swap_trapezoidal.py` (-ISB, -ISBO): `TRACE_DIGEST_64=98231525ba4d6a1a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-31 | [10.5281/zenodo.25808971](https://doi.org/10.5281/zenodo.25808971) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25801837](https://doi.org/10.5281/zenodo.25801837) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25760880](https://doi.org/10.5281/zenodo.25760880) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25719993](https://doi.org/10.5281/zenodo.25719993) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25646580](https://doi.org/10.5281/zenodo.25646580) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25645315](https://doi.org/10.5281/zenodo.25645315) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643447](https://doi.org/10.5281/zenodo.25643447) |

## Cite

```bibtex
@misc{jung25643446,
  author = {Jung, Henry Chan},
  title = {Which Crossing Swaps of Odd Pretzel Sums Give a Trapezoidal Difference? A Seifert-Matrix Model},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25808971}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
