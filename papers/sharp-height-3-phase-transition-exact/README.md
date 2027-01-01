# The Sharp Height-3 Phase Transition: Exact All-Height Quadratic Limit 1/2, Breaking the Height-2 Ceiling at d = 8, and Unit-Step All-K Fixed-Drop Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25472343](https://doi.org/10.5281/zenodo.25472343) · [All versions: 10.5281/zenodo.25472342](https://doi.org/10.5281/zenodo.25472342) · [Zenodo record](https://zenodo.org/records/25472343)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, height-3 Apery sets, phase transition, Sidon sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S with Apéry drop d = d_(m)(S) relative to m ∈ S {0}, the height-2 type-dimension excess t(S) − e(S) is unconditionally capped at ⌊(d² − 4d + 1)/3⌋ (asymptotic constant 1/3), whereas height-4 Sidon-reflection Apéry sets attain the universal all-height asymptotic constant 1/2 and beat height 2 for all d ≥ 9. This left open the exact height threshold: does height 3 sit strictly between 1/3 and 1/2, or does height 3 already reach 1/2? We settle this question completely, proving that height 3 is the sharp phase-transition threshold from 1/3 to 1/2. The proof rests on a unified four-line Height-3 Reflection-Duality Identity: setting C^(*) = 5m + σ with constant height 2 on [σ, m) makes every residue in [σ, m) automatically maximal, while every reflection pair {a, b} ⊆ (0, σ) X (a + b = σ, H(a) = 2, H(b) = 3) contributes exactly 1_(dec)(a) to t(S) − e(S), yielding the universal tally t(S) − e(S) = |S_(lo)|+|S_(hi)|−|X|. For every integer d ≥ 6 and K ≥ 0, our multiplicity height-3 family ℋ₃(d, K) achieves t(S) - e(S) = (d^2 - 6d + 8)/(2),improving the height-4 bound by +1 at every d ≥ 7, breaking the height-2 ceiling one step earlier at d = 8 (12 > 11 with m = 117, e = 84, t = 96, Δ = 12) and at d = 9 (17 > 16 > 15), and supporting unit-step all-K fixed-drop lifting ((m, e, t) ↦ (m + 1, e + 1, t + 1)). A scale-3 non-multiplicity variant ℋ₃^(nm)(B_(q), K) with μ(S) = m − 1 < m ∈ MinGen (S) achieves d = 2q + 6 and t(S) − e(S) = 2q² = (d − 6)²/2 for all q ≥ 2 and K ≥ 0 (strictly beating height 2 for all even d ≥ 24, with unit-step lifting). Consequently, the height-restricted extremal functions T_(max)^((h))(d) jump discontinuously at h = 3:_d→∞ T_max^(1)(d)d^2 = 0, _d→∞ T_max^(2)(d)d^2 = (1)/(3), _d→∞ T_max^(h)(d)d^2 = (1)/(2) for every h ≥ 3, and the same exact limit 1/2 holds at height 3 across all four multiplicity/minimal-generator regimes. All constructions, 733 exact rational dominance checks, 23 concrete height-3 instances, and four negative trap tests are verified with a standalone zero-floating-point Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-height-3-phase-transition-exact-reproduction-1.0.0.zip | 197,593 | `7e1badcd55060853325a61f722e0969e7118519cb00d7a12062a852af49c377b` | [Zenodo](https://zenodo.org/records/25472343/files/sharp-height-3-phase-transition-exact-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_sharp-height-3-phase-transition-exact.pdf](Jung_2026_sharp-height-3-phase-transition-exact.pdf) | 158,222 | `0a139fc3165d6ce278f84c0e173091929c1c87f4f3ac19c24b317bfcc4eab5e2` | [Zenodo](https://zenodo.org/records/25472343/files/Jung_2026_sharp-height-3-phase-transition-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_height3half.py`, `verify_height3half.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_height3half.py` (-ISB, -ISBO): `TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472343](https://doi.org/10.5281/zenodo.25472343) |

## Cite

```bibtex
@misc{jung25472342,
  author = {Jung, Henry Chan},
  title = {The Sharp Height-3 Phase Transition: Exact All-Height Quadratic Limit 1/2, Breaking the Height-2 Ceiling at d = 8, and Unit-Step All-K Fixed-Drop Lifting},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25472343}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
