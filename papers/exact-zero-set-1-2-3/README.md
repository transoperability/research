# The Exact Zero-Set 1,2,3,4,5,7 for Non-Periodic Axis Balancing of Three-Plaquette Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405208](https://doi.org/10.5281/zenodo.25405208) · [All versions: 10.5281/zenodo.25405207](https://doi.org/10.5281/zenodo.25405207) · [Zenodo record](https://zenodo.org/records/25405208)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette alternation, non-periodic scheduling, crosstalk mitigation, dynamic programming, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. During the final lockstep stage (a = k) of a center-rooted k-dimensional power-of-two grid, suppose a failed edge has P(v) = 3 valid partner plaquettes spanning A = 2 partner axes (two plaquettes on axis b₀, one on axis b₁). Can non-periodic switching eliminate all consecutive same-axis repeats without sacrificing the exact minimax bridge-edge load 2⌈μ_(k)/3⌉ and optimal penalty (ΔD, ΔG) = (3μ_(k), 4μ_(k))? One-sentence answer. Yes if and only if μ_(k) ∈ {1, 2, 3, 4, 5, 7}—so every worst-case power-of-two grid multiplicity up to n_(k) = 32 (μ_(max) = 7) admits a zero-repeat minimax schedule, while the exact global minimum same-axis repeat count for all μ_(k) ≥ 1 is max (0, q − 1) for μ_(k) ∈ {3q, 3q + 2} and max (0, q − 2) for μ_(k) = 3q + 1. Why it is beautiful. Dropping periodicity breaks the wrap-around barrier identified in SELF-W2-P01-OQ8 and rescues μ_(k) = 4 and μ_(k) = 7, creating a striking non-monotone threshold where μ_(k) = 6 forces one unavoidable same-axis repeat yet μ_(k) = 7 is the unique isolated largest zero. Exact scope. All results hold unconditionally for any (P(v), A) = (3, 2) lockstep Stage-k detour with multiplicity μ_(k) ≥ 1, verified by exact dynamic programming for 1 ≤ μ_(k) ≤ 15 and explicit full-grid simulation on G_(4 × 2 × 4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-zero-set-1-2-3.pdf |  | `0964c156885559b13b4041128b1f6cd0f95224879df1bb754dcc781b096e3563` | [Zenodo](https://zenodo.org/records/25405208/files/Jung_2026_exact-zero-set-1-2-3.pdf?download=1) |
| exact-zero-set-1-2-3-reproduction-1.0.0.zip |  | `1373ff3be565e5e1cac24adb9d2a5aac9457ee94ec909d4b44f3e328534ea6cd` | [Zenodo](https://zenodo.org/records/25405208/files/exact-zero-set-1-2-3-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq9.py` (-ISB, -ISBO): `DP mu=15 cap=5 bmax=10 min_axis_rep=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405208](https://doi.org/10.5281/zenodo.25405208) |

## Cite

```bibtex
@misc{jung25405207,
  author = {Jung, Henry Chan},
  title = {The Exact Zero-Set 1,2,3,4,5,7 for Non-Periodic Axis Balancing of Three-Plaquette Lockstep Fault Detours},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405208}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
