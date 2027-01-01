# The wL=5 Three-Phase Countdown and Post-Drop Third Regime on the Left-Only Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25472450](https://doi.org/10.5281/zenodo.25472450) · [All versions: 10.5281/zenodo.25472449](https://doi.org/10.5281/zenodo.25472449) · [Zenodo record](https://zenodo.org/records/25472450)

**Keywords:** numerical semigroups, nearly Gorenstein, trace ideal, canonical ideal, three-phase countdown, sawtooth cycle, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the three-phase countdown law on the left-only boundary w_(R) = 0 of interval-generated numerical semigroups S = ⟨x − w_(L), …, x⟩ (d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d, Δ(S) = |tr (K(S))/C(S)|) to w_(L) = 5, and resolve the third regime immediately following the exit drop at j_(drop) = p_(L) for w_(L) ∈ {3, 4}. First, for w_(L) = 5 and p_(L) ∈ {6, 7, 8, 9}, the zero at m₆ = 6p_(L) − 3 (k = 6) obeys the exact same universal three-phase template as w_(L) = 3 (m₄ = 4p_(L) − 1, k = 4) and w_(L) = 4 (m₃ = 3p_(L) − 1, k = 3): initial slope σ(6, p_(L)) = 8p_(L) + 2 on 0 ≤ j ≤ j_(max)(p_(L)) = ⌊(p_(L) − 1)/2⌋, parity breakpoint offset (1 + 2(p_(L) mod 2))p_(L) at j_(b) = j_(max) + 1, and second-regime slope σ(8, p_(L)) = σ(6, p_(L)) + 4p_(L) = 12p_(L) + 2 for L₂(p_(L)) = ⌊p_(L)/2⌋ − 1 steps. Second, observing the exact identity j_(b)(p_(L)) + L₂(p_(L)) + 1 = p_(L), we certify the post-drop third regime across p_(L) ∈ {6, …, 12}: for w_(L) = 3, the backward difference drops to 2p_(L) + 2 at j = p_(L), flips to −(p_(L) − 2) at j = p_(L) + 1, and holds constant at +2 for L₃(p_(L)) = ⌊p_(L)/2⌋ − 2 steps; for w_(L) = 4, it drops to p_(L) + 2 at j = p_(L) and holds constant at −2(p_(L) − 1) for L₂(p_(L)) steps. A pure-integer, division-free verifier (sys only, need = -inf) certifies 90/90 gate checks; its shifted control (--negative) yields 0/90 passing checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| wl-5-three-phase-countdown-post-reproduction-1.0.0.zip | 194,919 | `0eeb05e4457138b06018ccf479a2494bcd7397b320ff438c3b587b41922a509c` | [Zenodo](https://zenodo.org/records/25472450/files/wl-5-three-phase-countdown-post-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_wl-5-three-phase-countdown-post.pdf](Jung_2026_wl-5-three-phase-countdown-post.pdf) | 146,246 | `1b563a14bd02bc76f8af358ffea766e04af74e6faf7a6a593963c7f7b52b7939` | [Zenodo](https://zenodo.org/records/25472450/files/Jung_2026_wl-5-three-phase-countdown-post.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq101.py` (-ISB, -ISBO): `VERIFICATION: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472450](https://doi.org/10.5281/zenodo.25472450) |

## Cite

```bibtex
@misc{jung25472449,
  author = {Jung, Henry Chan},
  title = {The wL=5 Three-Phase Countdown and Post-Drop Third Regime on the Left-Only Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25472450}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
