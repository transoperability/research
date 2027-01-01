# The Sharp Height-3 Phase Transition: Exact All-Height Quadratic Limit limd→∞ Tmax^((3))(d)/d^2 = 1/2, Breaking the Height-2 Ceiling at d = 8 (12 > 11), and Unit-Step All-K Fixed-Drop Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25816179](https://doi.org/10.5281/zenodo.25816179) · [All versions: 10.5281/zenodo.25472342](https://doi.org/10.5281/zenodo.25472342) · [Zenodo record](https://zenodo.org/records/25816179)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, embedding dimension, height-3 Apery sets, phase transition, Sidon sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S with Apéry drop d = d_(m)(S) relative to m ∈ S {0}, the height-2 multiplicity type-dimension excess t(S) − e(S) is capped at ⌊(d² − 4d + 1)/3⌋ (asymptotic constant 1/3), whereas height-4 Sidon-reflection Apéry sets attain the universal all-height asymptotic constant 1/2 and beat height 2 for all d ≥ 9. We prove that height 3 is already the sharp phase-transition threshold from 1/3 to 1/2 across all four multiplicity and minimal-generator regimes. The proof combines a unified four-line Height-3 Reflection-Duality Identity () with a self-contained Centre-Uniqueness Lemma (Proposition) proving Δ(S):= N(C^(*)) − max_(C ≠ C^(*))N(C) > 0 at C^(*) = 5m + σ for all four constructions. For every integer d ≥ 6 and K ≥ 0, our multiplicity height-3 family ℋ₃(d, K) achieves t(S) - e(S) = ⌊ (d^2 - 6d + 8)/(2) ⌋, improving the height-4 bound by +1 at every d ≥ 7, breaking the height-2 ceiling at d = 8 (t − e = 12 > 11 with m = 117, e = 84, t = 96, and runner-up gap Δ = 12) and at d = 9 (17 > 16 > 15), and supporting unit-step all-K fixed-drop lifting ((m, e, t) ↦ (m + 1, e + 1, t + 1)). Scale-3 non-multiplicity variants ℋ₃^(nm)(B_(q), K) (even d = 2q + 6, t − e = 2q² = (d − 6)²/2) and ℋ₃^(nm, odd)(B_(q), K) (odd d = 2q + 7, t − e = 2q² + 2q = (d² − 12d + 35)/2) with μ(S) = m − 1 < m ∈ MinGen (S) close all four regimes for every sufficiently large integer d, locking the universal quadratic limit 1/2 at every height h ≥ 3. All constructions, 971 exact rational checks, 29 concrete height-3 instances with starting-point uniqueness verification, and six negative traps are verified by a standalone zero-floating-point Python script.

Open question. Tightening the linear O(d) term: Theorem (in the paper) improves the height-4 excess to (1)/(2) d^2 - 3d + 4 (even d), still leaving a (3)/(2) d - 3 gap to the universal ceiling C(d-1,2) = (1)/(2) d^2 - (3)/(2) d + 1 (or (3)/(2) d - 4 to the minimal-generator ceiling C(d-1,2) - 1 = (1)/(2) d^2 - (3)/(2) d). Can asymmetric (non-reflection-symmetric) height-3 or higher-height constructions reduce the linear deficit below −3d?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-height-3-phase-transition-exact-reproduction-1.0.1.zip |  | `ffaf6999131231f07190bd0f6cb38fb0933ddf2d5c3009b91d2d7f02befb14b6` | [Zenodo](https://zenodo.org/records/25816179/files/sharp-height-3-phase-transition-exact-reproduction-1.0.1.zip?download=1) |
| Jung_2026_sharp-height-3-phase-transition-exact.pdf |  | `d6d2a649e6935aa6c0f7e93c64b8d1b9c0ff5ef239d74b1924fe62648f753868` | [Zenodo](https://zenodo.org/records/25816179/files/Jung_2026_sharp-height-3-phase-transition-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_height3half.py`, `verify_height3half.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_height3half.py` (-ISB, -ISBO): `TOTAL_DEFECTS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25816179](https://doi.org/10.5281/zenodo.25816179) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472343](https://doi.org/10.5281/zenodo.25472343) |

## Cite

```bibtex
@misc{jung25472342,
  author = {Jung, Henry Chan},
  title = {The Sharp Height-3 Phase Transition: Exact All-Height Quadratic Limit limd→∞ Tmax^((3))(d)/d^2 = 1/2, Breaking the Height-2 Ceiling at d = 8 (12 > 11), and Unit-Step All-K Fixed-Drop Lifting},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816179}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
