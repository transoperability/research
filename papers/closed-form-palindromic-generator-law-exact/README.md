# Closed-Form Palindromic Generator Law and Exact Two-Element Pseudo-Frobenius Formulas at Even Width on <x-d, x-w, ..., x+w>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25468350](https://doi.org/10.5281/zenodo.25468350) · [All versions: 10.5281/zenodo.25468349](https://doi.org/10.5281/zenodo.25468349) · [Zenodo record](https://zenodo.org/records/25468350)

**Keywords:** numerical semigroup, canonical trace, Frobenius number, pseudo-Frobenius numbers, minimal generators, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine exact closed-form formulas for the two remaining even-width invariants of the canonical trace ideal tr (S_(w, 2)) = K_(S_(w, 2)) + (S_(w, 2): K_(S_(w, 2))) on the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2, d = 2 − w + 2wm, period T = 2wm + 2, and half-period T_(h) = wm + 1. First, we give a complete closed form for the palindromic minimal generator count μ(k) = μ(tr (S_(w, 2)(p(k), d))) across the entire half-period for even w = 2s: outside the Gorenstein endpoints (μ = 1), the initial edge (k = 1), and 4-point bridge plateaus of constant height 2w + 2 around each positive multiple of 2m, the left half splits into blocks b = ⌊(k − 1)/(2m)⌋ whose two sub-halves repeat (2w + 1 + 2b, 3w + 1 + 2b) and (4w − 1 − 2b, 3w − 1 − 2b), respectively. Corresponding entries across each block sum identically to 6w, independent of b, and for w ≥ 4, m ≥ 3 the global peak is max_(k)μ(k) = 4w − 1. Second, at every even-w, even-m apex (k = m, multiplicity e = x − d, colen (m) = m(wm − w + 1)), the two-element pseudo-Frobenius set PF (S_(w, 2)) = {q₀, F (S_(w, 2))} obeys the exact integer formulas F (S_(w, 2)) = 3de + 2colen (m) − 1 and q₀ = (3d − m/2 + 1)e + colen (m) − 1. Both laws are certified across 6/6 pure-integer gates with zero floating-point operations, zero division or modulo operators, and byte-identical dual-mode output.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-palindromic-generator-law-exact-reproduction-1.0.0.zip |  | `7fd13310f8e7c7bec9beee35845d24d743f8f0d1b6dfc1d6ffb382fa4f9a04b4` | [Zenodo](https://zenodo.org/records/25468350/files/closed-form-palindromic-generator-law-exact-reproduction-1.0.0.zip?download=1) |
| Jung_2026_closed-form-palindromic-generator-law-exact.pdf |  | `ca4e86990f8543eb6b045c1da6f177da3f80fc5c051d0adeb3eeddad5f01d280` | [Zenodo](https://zenodo.org/records/25468350/files/Jung_2026_closed-form-palindromic-generator-law-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq76.py` (-ISB, -ISBO): `SUMMARY: 6/6 gates PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468350](https://doi.org/10.5281/zenodo.25468350) |

## Cite

```bibtex
@misc{jung25468349,
  author = {Jung, Henry Chan},
  title = {Closed-Form Palindromic Generator Law and Exact Two-Element Pseudo-Frobenius Formulas at Even Width on <x-d, x-w, ..., x+w>},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25468350}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
