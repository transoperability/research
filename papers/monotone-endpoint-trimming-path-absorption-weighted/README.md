# Monotone Endpoint-Trimming Path Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25625471](https://doi.org/10.5281/zenodo.25625471) · [All versions: 10.5281/zenodo.25625470](https://doi.org/10.5281/zenodo.25625470) · [Zenodo record](https://zenodo.org/records/25625471)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, staggered center ignition, path trimming, fixed-point operator

## Abstract

Staggered center-first burning bounds for weighted graphs improve over uniform center-simultaneous bounds by granting early-ignited centers c_(j) an effective radius bonus (c_(r) − 1 − j) during the setup phase, thereby absorbing nearby bridge vertices into the residual budget τ. However, prior formulations still charged the full weighted length ⌈ √(L(P_i)) ⌉ of every residual path component P_(i), ignoring vertices on P_(i) already absorbed by the staggered center waves. We introduce monotone endpoint-trimming path absorption, replacing each static path term ⌈ √(L(P_i)) ⌉ with the τ-dependent trimmed subpath term ⌈ L_i^trim() ⌉ spanned between the first and last vertices of P_(i) with effective center distance d_(π)(v) > τ. We prove that the resulting residual operator G_(π)(τ) is monotonically non-increasing in τ and that b_(w)(G) ≤ c_(r) + τ_(trim)^(*) for its least fixed point τ_(trim)^(*) = min {τ ≥ ρ_(π): G_(π)(τ) ≤ τ}. Furthermore, we establish τ_(trim)^(*) ≤ τ_(untrimmed)^(*) with an explicit witness family achieving strict separation b_(w)(G) = c_(r) + τ_(trim)^(*) < c_(r) + τ_(untrimmed)^(*). Pure-integer dual-mode verification (15/15 checks, DIFF=0) confirms all bounds and exact burning numbers.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_monotone-endpoint-trimming-path-absorption-weighted.pdf |  | `d64d3ffee8efcd14e545a0cbe379614fae5e1348fb617da863fe0a3763c7cd01` | [Zenodo](https://zenodo.org/records/25625471/files/Jung_2026_monotone-endpoint-trimming-path-absorption-weighted.pdf?download=1) |
| monotone-endpoint-trimming-path-absorption-weighted-reproduction-1.0.0.zip |  | `8939a6d95417e4634e90598d0b1bcc90b1c82592885db0b4cfa6c3ad28d0d2ef` | [Zenodo](https://zenodo.org/records/25625471/files/monotone-endpoint-trimming-path-absorption-weighted-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 large=3 neg=2 total=15`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625471](https://doi.org/10.5281/zenodo.25625471) |

## Cite

```bibtex
@misc{jung25625470,
  author = {Jung, Henry Chan},
  title = {Monotone Endpoint-Trimming Path Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625471}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
