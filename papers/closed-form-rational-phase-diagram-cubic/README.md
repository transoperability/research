# Closed-Form Rational Phase Diagram and Cubic-Free Dispatch for Asymmetric Bounded Fourth Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25432241](https://doi.org/10.5281/zenodo.25432241) · [All versions: 10.5281/zenodo.25431713](https://doi.org/10.5281/zenodo.25431713) · [Zenodo record](https://zenodo.org/records/25432241)

**Keywords:** fourth central moment, phase diagram, asymmetric support, mean absolute deviation, Stieltjes dual, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Previous work [20] reduced the asymmetric bounded fourth central moment supremum U₄(L, d, v) = sup {𝔼[Y⁴]: Y ∈ [−s, M], 𝔼Y = 0, 𝔼|Y| = d, 𝔼Y² = v} (s = min (L, R) < M = max (L, R), s + M = 1) to three radical-free rational regimes: (B) {−s, x, M}, (S) {−x, x, M}, and (C) {−s, −y, M}, selected using a cubic non-negativity gate. Here we resolve the phase-boundary question completely in closed rational form. Two elementary curves, v_(low)(s, d) = d − sM and v_(high)(M, d) = M²d/(2M − d), partition the entire interior feasible domain {(d, v): 0 < d < 2sM, v_(min)(s, d) < v < d/2} into three strictly ordered bands B < S < C. Four exact linear factorizations prove that v_(low) < v_(high) < d/2 everywhere, that regime (B) is identically empty for all d ≤ s, and that regime (B) is strictly non-empty if and only if s < d < 2sM. The three regimes meet only at the Bernoulli corner (d, v) = (2sM, sM), yielding an O(1), cubic-free regime dispatcher. Exact pure-rational verification passes 10/10 checks across 99 boundary factorizations and 1,881/1,881 interior grid points (s ∈ {1/20, …, 9/20}), certifying 211 regime (B) strict wins, 1,227 regime (S) exact ties, and 443 regime (C) strict wins with zero violations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_closed-form-rational-phase-diagram-cubic.pdf |  | `702d25606f40e5c89cf1bd0c4b8bc76d4a9bd4742b16a43dbb7622e7c37c0c72` | [Zenodo](https://zenodo.org/records/25432241/files/Jung_2026_closed-form-rational-phase-diagram-cubic.pdf?download=1) |
| closed-form-rational-phase-diagram-cubic-reproduction-1.0.1.zip |  | `376247f0bbd3c2264a909b1f0c098d7bb71b168104340e0de75e085c8e3f20fd` | [Zenodo](https://zenodo.org/records/25432241/files/closed-form-rational-phase-diagram-cubic-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_mmv_phase_diagram.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_phase_diagram.py` (-ISB, -ISBO): `D_EQ_S_CROSS: s=1/5 d=1/5 v_low=1/25`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25432241](https://doi.org/10.5281/zenodo.25432241) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25431714](https://doi.org/10.5281/zenodo.25431714) |

## Cite

```bibtex
@misc{jung25431713,
  author = {Jung, Henry Chan},
  title = {Closed-Form Rational Phase Diagram and Cubic-Free Dispatch for Asymmetric Bounded Fourth Central Moments},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25432241}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
