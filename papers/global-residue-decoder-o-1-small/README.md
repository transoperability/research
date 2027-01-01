# Global Residue Decoder, Conjectured Small-d Three-Column Localization, and Complete Closure for <x, g1, g2, x+1>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25666031](https://doi.org/10.5281/zenodo.25666031) · [All versions: 10.5281/zenodo.25467637](https://doi.org/10.5281/zenodo.25467637) · [Zenodo record](https://zenodo.org/records/25666031)

**Keywords:** numerical semigroups, Apery sets, Frobenius number, residue decoder, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery sets

## Abstract

We study the four-generator numerical semigroup S = ⟨x, g₁, g₂, h⟩ with x = pd + 2, a = g₁ = x − d, b = g₂ = x − 1, and h = x + 1 across the full parameter domain p ≥ 4 and d ≥ 2, including the small-d regime 2 ≤ d < p − 3. First, we give a global, gap-free proof of the three-candidate residue decoder: for every 0 ≤ t < x, setting k = min (⌊t/d⌋, p − 1) and j = t − kd, the exact Apéry value in residue −t (mod x) is A(t) = min {ka + jb, (x − t)h, (k + 1)a + (d − j)h if k < p − 1}, with exact tie classification and zero local-to-global assumptions. Second, we analyze the resulting piecewise-linear tent envelope on each column k to obtain a proved O(p) exact Frobenius algorithm (at most four evaluations per column), and we conjecture that for p ≥ 6 and 2 ≤ d < p − 3 the global maximum is localized to at most three adjacent columns k = p − s with s ∈ {s₀ − 1, s₀, s₀ + 1}, where s₀ = ⌊(p + d − 2)/(d + 1)⌋, which would reduce F(S) to O(1) arithmetic operations (no analytic proof is given). Third, we give a self-contained proof of the R_(B) eviction staircase drop Δ_(h)(c₁, e) = (q(p − 3) + 2e)x across all p ≥ 4 and d ≥ 2 via the explicit witness (s, 2q − e), and record a minor constant correction for the even-d proof difference (W(C) − W(B) = 1, not x). The decoder, the O(p) formula, and the R_(B) drop are proved for all p ≥ 4, d ≥ 2; the three-column localization is a conjecture verified by a strict pure-integer script for 6 ≤ p ≤ 20 (decoder and drop checks cover p ≤ 12, 2 ≤ d ≤ min (12, p + 1)).

Open question. Strict analytic proof of Conjecture (in the paper) (and its two-column sharpening). Replace the heuristic balance comparison with a short explicit inequality showing that s ∉ {s₀ − 1, s₀, s₀ + 1} (or even s ∉ {s₀, s₀ + 1}) can never strictly beat the best of those columns for any p ≥ 6 and 2 ≤ d < p − 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-residue-decoder-o-1-small-reproduction-1.0.2.zip |  | `f065c6595d1a07e69cd3d287c261938b52d331fc867e57af0272b3f1b421b885` | [Zenodo](https://zenodo.org/records/25666031/files/global-residue-decoder-o-1-small-reproduction-1.0.2.zip?download=1) |
| Jung_2026_global-residue-decoder-o-1-small.pdf |  | `1242e9d8e8d1c45c2d5fc28491afd3ed433683e01fec706de6f75d728a610b29` | [Zenodo](https://zenodo.org/records/25666031/files/Jung_2026_global-residue-decoder-o-1-small.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq56.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25666031](https://doi.org/10.5281/zenodo.25666031) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25512475](https://doi.org/10.5281/zenodo.25512475) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467638](https://doi.org/10.5281/zenodo.25467638) |

## Cite

```bibtex
@misc{jung25467637,
  author = {Jung, Henry Chan},
  title = {Global Residue Decoder, Conjectured Small-d Three-Column Localization, and Complete Closure for <x, g1, g2, x+1>},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25666031}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
