# Tie-Break-Invariant Zero-Drop Tightness and Universal Collapse in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25771945](https://doi.org/10.5281/zenodo.25771945) · [All versions: 10.5281/zenodo.25624465](https://doi.org/10.5281/zenodo.25624465) · [Zenodo record](https://zenodo.org/records/25771945)

**Keywords:** laminar fault detours, jump-peel water-filling, tie-break invariance, zero-drop tightness, universal collapse, fragile tie fraction, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under a fixed canonical site-index tie-breaker (Δ_(p)(h_(p)), p), simultaneous zero-drop across all skipped intermediate levels of Full-Suffix Jump-Peel is governed by a single lexicographic comparison at the deepest skipped level. Yet in real systems where site labels are arbitrary, a +1 unit shift can turn a tie into a reversal. Here we remove tie-breaking dependence completely. Fixing the pre-peel baseline h̃^((r)) on S_(r) and assuming at least one skipped level (k^(*) ≥ r + 2) with non-empty inner and outer rings M_(in)(j) = S_(j) S_(k^(*)) and M_(out)(j) = S_(r) S_(j), we define the value-only thresholds ν_(in)(j, δ) on M_(in)(j) and ν_(out)(j, 1) on M_(out)(j). We prove that zero drop holds across every tie-breaking permutation π ∈ 𝔖_(|A|) of the annulus A = S_(r) S_(k^(*)) if and only if the strict scalar inequality ν_(in)(j, δ) < ν_(out)(j, 1) holds. By nesting monotonicity, universal simultaneous zero-drop across all (π, j) collapses to ν_(in)(k^(*) − 1, δ) < ν_(out)(k^(*) − 1, 1), yielding a sharp trichotomy—ROBUST (ν_(in) < ν_(out), fraction 1), FRAGILE (ν_(in) = ν_(out), surviving fraction exactly 1/(1 + o) for arbitrary δ ≥ 1 singleton inner rings, where o counts outer sites attaining the tie value; in particular 1/|A| when every annulus site ties), and FAILS (ν_(in) > ν_(out), fraction 0). Exhaustive dual-mode pure-integer verification over all 138 annulus permutations across 13 instances (covering L ∈ {3, 4, 5}, a partial-tie witness with o = 1 and surviving fraction 3/6 = 1/2, a δ = 2 failing jump, a δ = 2 singleton-inner fragile witness with o = 2 and surviving fraction 2/6 = 1/3, and a multi-site ring) confirms every prediction exactly.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tie-break-invariant-zero-drop-tightness-reproduction-1.0.2.zip |  | `dce43a467d818967a56f16de8c9ce0f750bc2b8c5aae2eb814ff1325507b9f43` | [Zenodo](https://zenodo.org/records/25771945/files/tie-break-invariant-zero-drop-tightness-reproduction-1.0.2.zip?download=1) |
| Jung_2026_tie-break-invariant-zero-drop-tightness.pdf |  | `b0d906dc6f1a4768128f1c35c3ed5c0a9bbcecedb7d46a1286e7ccbd032f5c42` | [Zenodo](https://zenodo.org/records/25771945/files/Jung_2026_tie-break-invariant-zero-drop-tightness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq22.py` (-ISB, -ISBO): `SUMMARY PASSED=13 FAILED=0 INSTANCES=13 TOTAL_PERMS=138 FRAC_CHECKED=5 TRICHOTOMY_COMPLETE=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25771945](https://doi.org/10.5281/zenodo.25771945) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25644286](https://doi.org/10.5281/zenodo.25644286) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624466](https://doi.org/10.5281/zenodo.25624466) |

## Cite

```bibtex
@misc{jung25624465,
  author = {Jung, Henry Chan},
  title = {Tie-Break-Invariant Zero-Drop Tightness and Universal Collapse in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25771945}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
