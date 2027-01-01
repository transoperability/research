# Simultaneous Minimum Axis and Plaquette Repeats in Weighted Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25640427](https://doi.org/10.5281/zenodo.25640427) · [All versions: 10.5281/zenodo.25623953](https://doi.org/10.5281/zenodo.25623953) · [Zenodo record](https://zenodo.org/records/25640427)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, axis scheduling, plaquette scheduling, crosstalk mitigation, multiset ordering, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. When a weighted plaquette allocation h = (h₀, …, h_(P − 1)) ∈ ℤ_(≥ 0)^(P) forces consecutive same-axis repeats (2H_(max) > μ + 1), there is an unavoidable axis-repeat floor R_(axis)^(min) = 2H_(max) − μ − 1. Among all schedules attaining this axis-repeat floor, what is the exact minimum number of consecutive same-plaquette repeats R_(plaq)? One-sentence answer. There is zero trade-off between axis repeats and plaquette repeats: for every h and every axis partition α, a single schedule, linear in the output length μ up to sorting, simultaneously achieves both individual global lower bounds R_(axis)(S^(*)) = max (0, 2H_(max) − μ − 1) and R_(plaq)(S^(*)) = max (0, 2h_(max) − μ − 1), where h_(max) = max_(p)h_(p). Why it is beautiful. Placing a currently heaviest remaining plaquette of the dominant axis a^(*) before each non-a^(*) separator preserves the invariant 2r_(max) ≤ L_(rem) + R_(other) + 1 in one line for both unique and tied maximizers, reducing the tail to the exact zero-repeat theorem. Exact scope. holds unconditionally for every P ≥ 1, every nonempty allocation μ ≥ 1, and every axis map α, resolving Open Question 2 of. All witnesses are certified against exact lexicographic dynamic programming in pure integer arithmetic with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_simultaneous-minimum-axis-plaquette-repeats-weighted.pdf](Jung_2026_simultaneous-minimum-axis-plaquette-repeats-weighted.pdf) | 131,654 | `680c963689a4c09ea68700ae16f163059015c019a90d548aee55c5221a661862` | [Zenodo](https://zenodo.org/records/25640427/files/Jung_2026_simultaneous-minimum-axis-plaquette-repeats-weighted.pdf?download=1) |
| simultaneous-minimum-axis-plaquette-repeats-weighted-reproduction-1.0.1.zip | 142,033 | `c1b33178e545e97eeccc47affdfe59c11d58652be2a83145bc038da025713cfd` | [Zenodo](https://zenodo.org/records/25640427/files/simultaneous-minimum-axis-plaquette-repeats-weighted-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq12.py` (-ISB, -ISBO): `OQ10_FORCED steep_6_4 mu=6 h=(3, 2, 1, 0) alpha=(0, 0, 1, 1) Hmax=5 hmax=3 Rax=3 Rpl=0 wit=[0, 2, 0, 1, 0, 1]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25640427](https://doi.org/10.5281/zenodo.25640427) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623954](https://doi.org/10.5281/zenodo.25623954) |

## Cite

```bibtex
@misc{jung25623953,
  author = {Jung, Henry Chan},
  title = {Simultaneous Minimum Axis and Plaquette Repeats in Weighted Lockstep Fault Detours},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25640427}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
