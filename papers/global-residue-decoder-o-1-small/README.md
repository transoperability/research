# Global Residue Decoder, Small-d Three-Column Localization, and Complete Closure for <x, g1, g2, x+1>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25512475](https://doi.org/10.5281/zenodo.25512475) · [All versions: 10.5281/zenodo.25467637](https://doi.org/10.5281/zenodo.25467637) · [Zenodo record](https://zenodo.org/records/25512475)

**Keywords:** numerical semigroups, Apery sets, Frobenius number, residue decoder, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery sets

## Abstract

We complete the classification of the four-generator numerical semigroup S = ⟨x, g₁, g₂, h⟩ with x = pd + 2, a = g₁ = x − d, b = g₂ = x − 1, and h = x + 1 across the entire domain p ≥ 4 and d ≥ 2, including the previously open small-d regime 2 ≤ d < p − 3. First, we present a global, gap-free proof of the three-candidate residue decoder: for every 0 ≤ t < x, setting k = min (⌊t/d⌋, p − 1) and j = t − kd, the exact Apéry value in residue −t (mod x) is A(t) = min {ka + jb, (x − t)h, (k + 1)a + (d − j)h if k < p − 1}, with exact tie classification and zero local-to-global assumptions. Second, we analyze the resulting piecewise-linear tent envelope on each column k to obtain an O(p) exact Frobenius algorithm (at most four evaluations per column), and we conjecture, and verify exactly for 6 ≤ p ≤ 20 (Section 4), that for 2 ≤ d < p − 3 the global maximum is localized to at most three adjacent columns k = p − s with s ∈ {s₀ − 1, s₀, s₀ + 1}, where s₀ = ⌊(p + d − 2)/(d + 1)⌋, which would reduce F(S) to O(1) arithmetic operations (no analytic proof is given). Third, we close the R_(B) eviction staircase drop (q(p − 3) + 2c₂)x across the full p ≥ 4, d ≥ 2 domain (handling the small-d wrap case m = 1, c₁ = p) and record a minor constant correction for the even-d proof difference (W(C) − W(B) = 1, not x). All claims are verified by a strict pure-integer script across p ∈ {4, …, 20}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-residue-decoder-o-1-small-reproduction-1.0.1.zip | 124,088 | `2bf697cb2adf4989df0990cca19a15fa31ed75faf491c64d3c261ad86da6c5b3` | [Zenodo](https://zenodo.org/records/25512475/files/global-residue-decoder-o-1-small-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_global-residue-decoder-o-1-small.pdf](Jung_2026_global-residue-decoder-o-1-small.pdf) | 114,827 | `82fea0bee8dae72d481a89507e04c4f1010fd6175595b7007fa515edb14a050f` | [Zenodo](https://zenodo.org/records/25512475/files/Jung_2026_global-residue-decoder-o-1-small.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq56.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25512475](https://doi.org/10.5281/zenodo.25512475) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467638](https://doi.org/10.5281/zenodo.25467638) |

## Cite

```bibtex
@misc{jung25467637,
  author = {Jung, Henry Chan},
  title = {Global Residue Decoder, Small-d Three-Column Localization, and Complete Closure for <x, g1, g2, x+1>},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25512475}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
