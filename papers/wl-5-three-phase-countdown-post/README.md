# Finite-Range Certification of the wL = 5 Three-Phase Countdown and Post-Drop Third Regime for T = ⟨ S, e ⟩ on wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25817562](https://doi.org/10.5281/zenodo.25817562) · [All versions: 10.5281/zenodo.25472449](https://doi.org/10.5281/zenodo.25472449) · [Zenodo record](https://zenodo.org/records/25817562)

**Keywords:** numerical semigroups, canonical ideal, colon ideal, trace ideal, Apery set, three-phase countdown, sawtooth cycle, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We certify, within explicit finite parameter ranges on the left-only boundary w_(R) = 0 of two-sided interval perturbations ⟨x − w_(L), …, x + w_(R)⟩, two structural patterns for the enlarged numerical semigroup T_(w_(L), m, p_(L)) = ⟨e, x − w_(L), …, x⟩ = S_(w_(L), m, p_(L)) + eℕ, where S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩, d = 2 + w_(L)m, x = p_(L)d + 2, a = x − w_(L), and e = x − d < a is the multiplicity of T (e ∉ S). Writing K = K(T) for the standard canonical ideal and I = (T: K) for its colon ideal (not the usual conductor [F(T) + 1, ∞)), the checked invariant is Δ(T) = |(K + I) I|. First, for w_(L) = 5 and p_(L) ∈ {6, 7, 8, 9}, the zero Δ(T_(m₆)) = 0 at m₆ = 6p_(L) − 3 (k = 6) obeys the same three-phase template previously certified for w_(L) = 3 (m₄ = 4p_(L) − 1, k = 4) and w_(L) = 4 (m₃ = 3p_(L) − 1, k = 3): slope σ(6, p_(L)) = 8p_(L) + 2 on 0 ≤ j ≤ j_(max)(p_(L)) = ⌊(p_(L) − 1)/2⌋, parity breakpoint offset (1 + 2(p_(L) mod 2))p_(L) at j_(b) = j_(max) + 1, and second-regime slope σ(8, p_(L)) = 12p_(L) + 2 for L₂(p_(L)) = ⌊p_(L)/2⌋ − 1 steps. Second, using j_(b)(p_(L)) + L₂(p_(L)) + 1 = p_(L), we certify the post-drop third regime for w_(L) ∈ {3, 4} and p_(L) ∈ {6, …, 12}: for w_(L) = 3, backward first differences equal 2p_(L) + 2 at j = p_(L), −(p_(L) − 2) at j = p_(L) + 1, and +2 for L₃(p_(L)) = ⌊p_(L)/2⌋ − 2 steps; for w_(L) = 4, they equal p_(L) + 2 at j = p_(L) and −2(p_(L) − 1) for L₂(p_(L)) steps. A pure-integer, division-free script (sys only, finite sentinel inf = 10¹⁸) certifies 90/90 checks (30 + 30 + 30), with its shifted control (--negative) yielding 0/90. We do not identify Δ(T) = 0 with the nearly Gorenstein property.

Open question. Zero-locus formula for general w_(L) ≥ 3. The certified zeros of Δ(T) sit at m₄ = 4p_(L) − 1 (w_(L) = 3), m₃ = 3p_(L) − 1 (w_(L) = 4), and m₆ = 6p_(L) − 3 (w_(L) = 5). Find the general mapping w_(L) ↦ (k, m_(k)) for all w_(L) ≥ 3, starting with w_(L) = 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| wl-5-three-phase-countdown-post-reproduction-1.0.1.zip |  | `f53599632d427a8fb2a948275dd77243b4b12e1234f846ef57319916a469a862` | [Zenodo](https://zenodo.org/records/25817562/files/wl-5-three-phase-countdown-post-reproduction-1.0.1.zip?download=1) |
| Jung_2026_wl-5-three-phase-countdown-post.pdf |  | `5ac6746404b7cf4874a2ccbff3686dcc5739d95089323a69b5e98fff3d5ef574` | [Zenodo](https://zenodo.org/records/25817562/files/Jung_2026_wl-5-three-phase-countdown-post.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_three_phase_countdown.py` (-ISB, -ISBO): `VERIFICATION: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25817562](https://doi.org/10.5281/zenodo.25817562) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472450](https://doi.org/10.5281/zenodo.25472450) |

## Cite

```bibtex
@misc{jung25472449,
  author = {Jung, Henry Chan},
  title = {Finite-Range Certification of the wL = 5 Three-Phase Countdown and Post-Drop Third Regime for T = ⟨ S, e ⟩ on wR = 0},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25817562}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
