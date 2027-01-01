# Symmetric Residues and Canonical Trace Waves in Interval Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25831164](https://doi.org/10.5281/zenodo.25831164) · [All versions: 10.5281/zenodo.25468213](https://doi.org/10.5281/zenodo.25468213) · [Zenodo record](https://zenodo.org/records/25831164)

**Keywords:** numerical semigroups, canonical trace ideal, frozen Gorenstein zero, standing wave, colength, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Along the bounded branches d = 2 − w + 2wm (m ≥ 1) of the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2 and even period T = d + w = 2(wm + 1), the earlier releases in this series (Concept DOI 10.5281/zenodo.25468213; versions 1.0.2, 1.0.3, and 1.0.4 at 10.5281/zenodo.25678582, 10.5281/zenodo.25685648, and 10.5281/zenodo.25690182) unified the Gorenstein zero anchor onto the w-independent residue r₀ ≡ 1 − 2m (mod T), tracked the w = 2 flat-top triangle for m ≤ 4, and observed a nested midpoint wave at w = 3 expanding from [8, 14, 8] (m = 2) to [8, 14, 9, 14, 8] (m = 3) to [8, 14, 9, 18, 9, 14, 8] (m = 4). Here we resolve the continuations beginning at m = 5 and m = 6, complete the all-m symmetry proof (Theorem 1′) and its exact Frobenius closed forms (Corollary 1), and extend the verified profiles through m = 11 (w = 3) and m = 14 (w = 2, with Remark 1). First, for even w, the antipodal zero reduces identically to r₁ ≡ (1 − 2m) + (wm + 1) = (w − 2)m + 2 (mod T); consequently, at w = 2 the (w − 2)m term vanishes and the second Gorenstein zero is frozen at the constant residue r₁ = 2 for every m ≥ 1, with strictly smaller Frobenius number F(r₁) = 288m³ + 216m² + 36m + 1 than F(r₀) = 440m³ + 308m² + 44m + 1. Second, the w = 2 pure flat-top triangle law colen (k) = (2m − 1)min (k, T_(h) − k) holds identically at m = 5 (T_(h) = 11, apex 45), and across m = 1, …, 12 the apex satisfies colen (m) = m(2m − 1) with generator count μ = [6, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5, 7, 5] (6 at m = 1, alternating 5/7 for m = 2, …, 14; m ≤ 12 in the 9-gate script and m = 13, 14 in Remark 1). Third, at w = 3, m = 5 (d = 29, T = 32, r₀ = 23, mid = 16), the centered generator profile over mid + {−4, …, 4} reads [8, 14, 9, 18, 9, 18, 9, 14, 8]; extending through m = 6, 7, 8, 9 shows that the peaks saturate at 18 = 6w inside the period-2 core [8, 14, (9, 18)^(m − 3), 9, 14, 8]. All computations are certified by a pure-integer Python script with zero floating-point operations, a failing negative control, and strict argument checking.

Open question. Uniqueness of Gorenstein residues. Are r₀ and (for even w) r₁ the only Gorenstein residues modulo T? (Confirmed by full-residue scans for all (w, m) with wm ≤ 6, and additionally for the samples (3, 6), (3, 7), (3, 8), (2, 9), (2, 10), (4, 6), (5, 4) up to wm ≤ 24, and (3, 10) where the sole zero is {43} = {r₀}.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_frozen-r-2-zero-at-w.pdf |  | `535a0215de19ec0b2e9ac8a8974c5551b7b4f2158bfdf6e5df288335f9af3eb6` | [Zenodo](https://zenodo.org/records/25831164/files/Jung_2026_frozen-r-2-zero-at-w.pdf?download=1) |
| frozen-r-2-zero-at-w-reproduction-1.0.6.zip |  | `06804f73cc28207c48b3ed2790bf56731491d942bc75cd15505c7fb11615fd8a` | [Zenodo](https://zenodo.org/records/25831164/files/frozen-r-2-zero-at-w-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq72.py` (-ISB, -ISBO): `SUMMARY: 9/9 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25831164](https://doi.org/10.5281/zenodo.25831164) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25696720](https://doi.org/10.5281/zenodo.25696720) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25690182](https://doi.org/10.5281/zenodo.25690182) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25685648](https://doi.org/10.5281/zenodo.25685648) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678582](https://doi.org/10.5281/zenodo.25678582) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25480751](https://doi.org/10.5281/zenodo.25480751) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468214](https://doi.org/10.5281/zenodo.25468214) |

## Cite

```bibtex
@misc{jung25468213,
  author = {Jung, Henry Chan},
  title = {Symmetric Residues and Canonical Trace Waves in Interval Numerical Semigroups},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25831164}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
