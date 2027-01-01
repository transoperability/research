# Tetradecic Window Opening at Modulus 3^(43): 21/13/13 Tridecic-Only Mismatch Profile, 21-Term Q3(σ)^(14) Support, and Thirteen-Level Twin Repunit Re-Convergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25628518](https://doi.org/10.5281/zenodo.25628518) · [All versions: 10.5281/zenodo.25441546](https://doi.org/10.5281/zenodo.25441546) · [Zenodo record](https://zenodo.org/records/25628518)

**Keywords:** 3-adic expansion, Catalan valuation, Wolstenholme shift, twin repunit tower, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We work at modulus 3⁴³ (the first level of the pure-tetradecic window 3⁴³–3⁴⁵; levels 3⁴⁴ and 3⁴⁵ remain open, Section 5) with the 3-adic branch series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) defined explicitly via the packaged quartic Hensel recursion. The finite Luce-mixture identification problem that motivates this series is Suleymanov’s; the series itself is not in that paper. At modulus MOD_(Y) = 3⁴³ = 328,256,967,394,537,077,627 (difference modulus MOD_(D) = 3⁴⁰), the fourteenth Catalan weight activates at exact valuation v₃(c₁₄) = 39 with unit part u = c₁₄/3³⁹ satisfying u ≡ 1 (mod 3), u ≡ 7 (mod 9), and u ≡ 25 (mod 27), while c₁₅, c₁₆, c₁₇ vanish modulo 3⁴⁰. Over 0 ≤ k < 120, truncating at m ≤ 14 achieves 0/120 mismatches, whereas omitting m = 14 yields 47/120 mismatches beginning at k = 28 with residue split 21/13/13 across k ≡ 0, 1, 2 (mod 3). The governing Frobenius polynomial Q₃(σ)¹⁴ (mod 3) contains exactly 21 nonzero terms across shifts [28, 56] (max shift = 56, 9/6/6 mod 3 split, 11 terms of coefficient 1 and 10 of coefficient 2). Using the quadratic Wolstenholme shift at B = 3¹⁰ cross-checked modulo 3⁴⁵, we evaluate the base block m_(base) = 122 (verified both by the fast evaluator and by direct series summation to N = 400) and compute via the packaged fast evaluator that the twin repunit tower yields y₁ = y₂ = 2 ⋅ 3⁴² at m = 30, matching the alternating sequence (2, 1, 2, 1, …, 2) ⋅ 3^(h − 1) across levels h = 31–43 (heights h < 43 as reported in the previous companion window), before vanishing modulo 3⁴³ at m = 31 (a truncation-modulus effect).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_tetradecic-window-opening-at-modulus-343.pdf |  | `3760ed82071ae7ef1a58cdb2fd46731cdeb60198eb8d5df55a5cbda94f5b2a38` | [Zenodo](https://zenodo.org/records/25628518/files/Jung_2026_tetradecic-window-opening-at-modulus-343.pdf?download=1) |
| tetradecic-window-opening-at-modulus-343-reproduction-1.0.4.zip |  | `66c212d286a1fed4d65bb65c6250f36f5807844dbdf1b7170834c2baf8fdd4ae` | [Zenodo](https://zenodo.org/records/25628518/files/tetradecic-window-opening-at-modulus-343-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod328256967394537077627_tetradecic.py` (-ISB, -ISBO): `passed=79 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25628518](https://doi.org/10.5281/zenodo.25628518) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25601665](https://doi.org/10.5281/zenodo.25601665) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544577](https://doi.org/10.5281/zenodo.25544577) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511280](https://doi.org/10.5281/zenodo.25511280) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25441547](https://doi.org/10.5281/zenodo.25441547) |

## Cite

```bibtex
@misc{jung25441546,
  author = {Jung, Henry Chan},
  title = {Tetradecic Window Opening at Modulus 3^(43): 21/13/13 Tridecic-Only Mismatch Profile, 21-Term Q3(σ)^(14) Support, and Thirteen-Level Twin Repunit Re-Convergence},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628518}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
