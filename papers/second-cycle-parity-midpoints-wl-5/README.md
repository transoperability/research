# Second-Cycle Parity Midpoints on wL=5, the wL=6 Three-Phase Countdown, and an Arithmetic Zero Lattice on the Left-Only Boundary wR=0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25472491](https://doi.org/10.5281/zenodo.25472491) · [All versions: 10.5281/zenodo.25472490](https://doi.org/10.5281/zenodo.25472490) · [Zenodo record](https://zenodo.org/records/25472491)

**Keywords:** numerical semigroups, Apéry set, trace ideal, nearly Gorenstein, canonical trace, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We continue the exact study of the canonical-trace deficit Δ(S) = ∑_r=0^e-1 (c_r - t_r)/e on the left-only boundary family S_(m) = ⟨x − w_(L), …, x⟩ with d = 2 + w_(L)m, x = p_(L)d + 2, and multiplicity e = x − d, measured by the backward first difference bdiff(j) = Δ(S_(m₀ − j)) − Δ(S_(m₀ − (j − 1))). Earlier exact results established the universal bilinear countdown slope σ(k, p_(L)) = 2(k − 2)p_(L) + 2, the parity breakpoint offset π(p_(L))p_(L) with π(p_(L)) = 1 + 2(p_(L) mod 2), and the +4p_(L) slope jump to σ(k + 2, p_(L)) across w_(L) ∈ {3, 4, 5}. Here we resolve three open questions using an exact pure-integer verifier covering 141/141 checks (with 0/141 passing checks under --negative). First, on w_(L) = 5 at m₆ = 6p_(L) − 3 (p_(L) ∈ {6, …, 11}), the exit drop equals bdiff(p_(L)) = 7p_(L) + 2 and launches a complete second countdown cycle: L₂(p_(L)) = ⌊p_(L)/2⌋ − 1 steps at σ(4, p_(L)), a parity-gated midpoint step at σ(5, p_(L)) = 6p_(L) + 2 occurring if and only if p_(L) is odd, L₂(p_(L)) steps at σ(6, p_(L)), and a second exit bdiff(2p_(L) − 1) = p_(L) + 2 followed by −(3p_(L) − 2). Second, on w_(L) = 6 at m₄ = 4p_(L) − 2 (p_(L) ∈ {6, …, 11}), the exact same three-phase template holds with exit drop 3p_(L) + 2 and two +2 recovery steps. Third, w_(L) = 6 exhibits an arithmetic lattice of nearly Gorenstein zeros at m^((r)) = (3r + 1)p_(L) − 2r for r ∈ {1, 2, 3} and p_(L) ∈ {6, …, 10}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_second-cycle-parity-midpoints-wl-5.pdf](Jung_2026_second-cycle-parity-midpoints-wl-5.pdf) | 137,173 | `050c515e59ac62e053c65b665c80490fed5f6b69c637dc09751e1f81d32ad61a` | [Zenodo](https://zenodo.org/records/25472491/files/Jung_2026_second-cycle-parity-midpoints-wl-5.pdf?download=1) |
| second-cycle-parity-midpoints-wl-5-reproduction-1.0.0.zip | 172,369 | `0bd5a137904204685826df7183b91b7dada8fa9944cd8041768e3c63d9c9b034` | [Zenodo](https://zenodo.org/records/25472491/files/second-cycle-parity-midpoints-wl-5-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq102.py` (-ISB, -ISBO): `TOTAL: 141/141 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472491](https://doi.org/10.5281/zenodo.25472491) |

## Cite

```bibtex
@misc{jung25472490,
  author = {Jung, Henry Chan},
  title = {Second-Cycle Parity Midpoints on wL=5, the wL=6 Three-Phase Countdown, and an Arithmetic Zero Lattice on the Left-Only Boundary wR=0},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25472491}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
