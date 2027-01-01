# Offset Independence, Parity Period-Halving, and Breakdown of Triangular Colength on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25620335](https://doi.org/10.5281/zenodo.25620335) · [All versions: 10.5281/zenodo.25467862](https://doi.org/10.5281/zenodo.25467862) · [Zenodo record](https://zenodo.org/records/25620335)

**Keywords:** numerical semigroups, canonical trace ideal, offset independence, period halving, colength, residue, B2AGI, Transoperability, Theory of Transoperability, ToT, trace residue, colength. \textbfMSC 2020: 20M14, 13H10, 13D02

## Abstract

For the higher-width numerical semigroup family S_(w, a)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + a and period T = d + w, two natural extrapolations from the w = 2 theory fail sharply when tested directly. Defining the period-T colength slope σ(w, a, d) = colen (tr (S_(w, a)(p + T, d))) − colen (tr (S_(w, a)(p, d))), on the tested grid the zero-slope locus σ(w, a, d) = 0 is not given by 2w ∣ (d + w − a); instead, across all tested a ∈ {1, 2, 3, 4} and w ∈ {1, 2, 3}, it is independent of a and remains d = w + 1 or 2w ∣ (d + w − 2). At the degenerate offset a = 0, the locus stays unchanged for w ∈ {2, 3}, while for w = 1 the odd-d slope is 1 instead of 0. Second, on the bounded progression d = 2 − w + 2wm (m ≥ 1), where T = 2(wm + 1) is always even, on the tested grid, the shortest period of (colen (tr (S_(w, 2))), μ(tr (S_(w, 2)))) halves to T_(h) = T/2 (with two Gorenstein zeros per T) for even w, but remains full period T (with one Gorenstein zero and palindromic symmetry around T/2) for odd w. Moreover, the pure colength triangle (d-2)/(2)min(k, T_h-k) fails on all tested (w, m) with w ≥ 3 and m ≥ 2, and the bound μ ≤ 2w + 3 fails at (w, d) = (3, 11) (μ = 14 > 9), (3, 17) (μ = 14 > 9), and (4, 22) (μ = 15 > 11)—as well as (5, 17) (μ = 22 > 13)—but holds at (4, 14), where max μ = 10 ≤ 11. The initial linear ramp colen(k) = (d-w)/(2)k holds for 0 ≤ k ≤ m on the tested grid. All claims on the tested grid—including (w, d) = (3, 17), (4, 22), (5, 17), the exact profiles of, all stated max μ values and their locations, the (5, 17) drop value of Open Question 3, the introductory (w, d, a) = (1, 3, 2) example, and the universal m = 1 flat μ check—are certified by a pure-integer Python verifier (Gates 1–11) with zero floating-point operations, strict CLI argument validation, and a failing negative control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_offset-independence-parity-period-halving-breakdown.pdf |  | `36e7e7e88885b91794288529586cbe0ebc3eff79b62d5313dd52f982ffa30f0a` | [Zenodo](https://zenodo.org/records/25620335/files/Jung_2026_offset-independence-parity-period-halving-breakdown.pdf?download=1) |
| offset-independence-parity-period-halving-breakdown-reproduction-1.0.5.zip |  | `d224760c4987ed93fb605ede7d1e3eacd024985fb83775d4c2a8913569869292` | [Zenodo](https://zenodo.org/records/25620335/files/offset-independence-parity-period-halving-breakdown-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_offset_independence.py` (-ISB, -ISBO): `SUMMARY: 11/11 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25620335](https://doi.org/10.5281/zenodo.25620335) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616338](https://doi.org/10.5281/zenodo.25616338) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25604103](https://doi.org/10.5281/zenodo.25604103) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553630](https://doi.org/10.5281/zenodo.25553630) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509063](https://doi.org/10.5281/zenodo.25509063) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467863](https://doi.org/10.5281/zenodo.25467863) |

## Cite

```bibtex
@misc{jung25467862,
  author = {Jung, Henry Chan},
  title = {Offset Independence, Parity Period-Halving, and Breakdown of Triangular Colength on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620335}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
