# An Independent Certified Re-Check of Beam Stiffness Constants in Bowen et al. (2026)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25646813](https://doi.org/10.5281/zenodo.25646813) · [All versions: 10.5281/zenodo.25616728](https://doi.org/10.5281/zenodo.25616728) · [Zenodo record](https://zenodo.org/records/25646813)

**Keywords:** Euler-Bernoulli beam, interval arithmetic, certified computation, exact rational arithmetic, Taylor remainder bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present an independent, exact rational and Taylor-interval re-check of the Euler–Bernoulli beam stiffness constants, asymptotic series coefficients, and two-mode optimization ratios printed in the supplement of Bowen, Arora, Bawden, Carey, and Meng (arXiv:2612.34069v1, 2026). This note introduces no new physics and makes no claim on the thermodynamic force-sensing limit itself. Instead, it verifies the published closed forms and provides rigorous rational enclosures for the transcendental roots and derived constants. In particular, we certify the fundamental cantilever root β₁ ∈ [1.87510406, 1.87510407] together with a first-root monotonicity proof on (0, 2], recompute the clamped–clamped two-mode plateau ratios R₁ and R₃ directly from certified roots of cos βcosh β = 1, and record two benign presentation remarks: (i) Eqs. (S80), (S93), and (S95) print standard rounded decimals rather than truncated digits, and (ii) the clamp/interior decomposition of the ε² term in Eq. (S130) differs term by term from Eq. (S129) while preserving the same total. Pure standard-library Python scripts (passing all checks under dual-mode execution with five mutation tests rejected) and a Lean 4 file covering integer coefficient identities (with #print axioms statements; not compiled in the build sandbox, see RUN_RECORD.md) accompany this note.

Open question. (1) Does a kernel-verified, Mathlib-free Lean 4 proof of Taylor-remainder bounds for cos, sin, cosh, and sinh close the root brackets for β₁, β₂ and clamped–clamped β₁, β₃ directly inside the proof assistant? (2) What is the certified rational enclosure of the three-mode and general N-mode harmonic plateau R_opt^(N) = (∑_m=1^N R_2m-1^-1)^-1 below R₁? Start here. Reproduce T1–T7 and then extend test T6 to β₅ ∈ [17.27875, 17.27876] by running: python3 -I -S -B -W error verification/check_independent_beam_closures.py

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_beam-constants-recheck.pdf |  | `32093c4f8a1f35b429e25e0617b175a0698c27e1370b59bd66a7a05792b960af` | [Zenodo](https://zenodo.org/records/25646813/files/Jung_2026_beam-constants-recheck.pdf?download=1) |
| beam-constants-recheck-reproduction-1.0.2.zip |  | `96911135cb28b01e090d9c40759458241c232091f7b5f12d2b096db9e021ee36` | [Zenodo](https://zenodo.org/records/25646813/files/beam-constants-recheck-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `beam-constants-recheck-1.0.2`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BeamClosures.lean`: `'BeamClosures.thm3_zero_axiom_quartic_brackets_beta1_and_beta2' does not depend on any axioms`
- `check_independent_beam_closures.py` (-ISB, -ISBO): `MODE=NORMAL 7/7 PASS VERDICT=PASS`
- `verify_beam_closures.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS | VERDICT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25646813](https://doi.org/10.5281/zenodo.25646813) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25644273](https://doi.org/10.5281/zenodo.25644273) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616729](https://doi.org/10.5281/zenodo.25616729) |

## Cite

```bibtex
@misc{jung25616728,
  author = {Jung, Henry Chan},
  title = {An Independent Certified Re-Check of Beam Stiffness Constants in Bowen et al. (2026)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25646813}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
