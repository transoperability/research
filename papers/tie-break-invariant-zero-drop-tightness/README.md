# Tie-Break-Invariant Zero-Drop Tightness and Universal Collapse in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25644286](https://doi.org/10.5281/zenodo.25644286) · [All versions: 10.5281/zenodo.25624465](https://doi.org/10.5281/zenodo.25624465) · [Zenodo record](https://zenodo.org/records/25644286)

**Keywords:** laminar fault detours, jump-peel water-filling, tie-break invariance, zero-drop tightness, universal collapse, fragile tie fraction, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under a fixed canonical site-index tie-breaker (Δ_(p)(h_(p)), p), simultaneous zero-drop across all skipped intermediate levels of Full-Suffix Jump-Peel is governed by a single lexicographic comparison at the deepest skipped level. Yet in real systems where site labels are arbitrary, a +1 unit shift can turn a tie into a reversal. Here we remove tie-breaking dependence completely. Fixing the pre-peel baseline h̃^((r)) on S_(r) and assuming at least one skipped level (k^(*) ≥ r + 2) with non-empty inner and outer rings M_(in)(j) = S_(j) S_(k^(*)) and M_(out)(j) = S_(r) S_(j), we define the value-only thresholds ν_(in)(j, δ) on M_(in)(j) and ν_(out)(j, 1) on M_(out)(j). We prove that zero drop holds across every tie-breaking permutation π ∈ 𝔖_(|A|) of the annulus A = S_(r) S_(k^(*)) if and only if the strict scalar inequality ν_(in)(j, δ) < ν_(out)(j, 1) holds. By nesting monotonicity, universal simultaneous zero-drop across all (π, j) collapses to ν_(in)(k^(*) − 1, δ) < ν_(out)(k^(*) − 1, 1), yielding a sharp trichotomy—ROBUST (ν_(in) < ν_(out), fraction 1), FRAGILE (ν_(in) = ν_(out), surviving fraction exactly 1/(1 + o) for δ = 1 singleton inner rings, where o counts outer sites attaining the tie value; in particular 1/|A| when every annulus site ties), and FAILS (ν_(in) > ν_(out), fraction 0). Exhaustive dual-mode pure-integer verification over all 132 annulus permutations across 12 instances (covering L ∈ {3, 4, 5}, a partial-tie witness with o = 1 and surviving fraction 3/6 = 1/2, a δ = 2 jump, and a multi-site ring) confirms every prediction exactly.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tie-break-invariant-zero-drop-tightness-reproduction-1.0.1.zip | 160,654 | `69eb5b0c1281487dcfabf4a1b899cd5c6b47d20ed0116bb3c5b0f1e248cb4461` | [Zenodo](https://zenodo.org/records/25644286/files/tie-break-invariant-zero-drop-tightness-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_tie-break-invariant-zero-drop-tightness.pdf](Jung_2026_tie-break-invariant-zero-drop-tightness.pdf) | 151,821 | `812758f9ded604583a471fbe3eae5c6fdaef07c532b2753d41aeef5ef6b410c7` | [Zenodo](https://zenodo.org/records/25644286/files/Jung_2026_tie-break-invariant-zero-drop-tightness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq22.py` (-ISB, -ISBO): `SUMMARY PASSED=12 FAILED=0 INSTANCES=12 TOTAL_PERMS=132 FRAC_CHECKED=4 TRICHOTOMY_COMPLETE=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25644286](https://doi.org/10.5281/zenodo.25644286) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624466](https://doi.org/10.5281/zenodo.25624466) |

## Cite

```bibtex
@misc{jung25624465,
  author = {Jung, Henry Chan},
  title = {Tie-Break-Invariant Zero-Drop Tightness and Universal Collapse in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25644286}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
