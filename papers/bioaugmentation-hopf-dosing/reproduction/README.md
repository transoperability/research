# Exact Hopf Threshold and Oscillation-Suppressing Dosing Control (1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Date: December 25, 2026

## Scope

At the assumed Table 3 parameter values of Krishnan, Parthasarathy, and Seshaiyer
(arXiv:2612.12998v1, 2026; system (2.5a)--(2.5e)), using toxicity scaling factor `sigma`
(renamed from Fig. 2's carrying-capacity symbol `kappa`), this short research note
establishes:

- A unique supercritical Hopf threshold along the endemic branch (`u = 0`):
  `sigma_H in (0.6379458222, 0.6379458226)`, `Re c_1 in (-2.7262, -2.7261)`.
- A unique supercritical Hopf dosing threshold at `sigma = 1`:
  `u_H in (0.1982409085, 0.1982409086)`, vs clearing dose
  `u_crit in (0.5423192948, 0.5423192949)` (root of `31200 u^2 - 47100 u + 16367 = 0`).

Periodic orbits are proved only locally near `sigma_H` and `u_H`. No field-efficacy claim
is made.

## Contents

- `bioaugmentation-hopf-dosing-1.0.1.pdf` — compiled manuscript (A4, pdfLaTeX)
- `bioaugmentation-hopf-dosing-1.0.1.tex` — LaTeX source
- `check_independent_hopf.py`, `check_independent_hopf.out` — independent pure-`Fraction` checker (Sturm counts, outward-rounded rational intervals; AST: `floats=0, asserts=0`)
- `hopf_bracket_verifier.py`, `hopf_bracket_verifier.out` — pure-`Fraction` verifier (`16/16 PASS`, AST: `floats=0, asserts=0`; `linecache` replaced with `pathlib` for stdlib portability)
- `BioaugmentationHopf.lean`, `BioaugmentationHopf.out` — Lean 4 polynomial identities and arithmetic checks at Table 3 values (equilibrium branch, Jacobian, and `sigma_H` crossing are not formalized in Lean)
- `SHA256SUMS` — SHA-256 checksums for all other files in this directory

## Reproducing Checks

```bash
python3 -I -B check_independent_hopf.py
python3 -I -B hopf_bracket_verifier.py
python3 -I -B check_independent_hopf.py --mutate 1  # 1..7, all exit 1
python3 -I -B hopf_bracket_verifier.py --negative   # exit 1
```

The checkers use the symbol `kappa` for the toxicity factor called `sigma` in the manuscript (renamed to avoid the carrying-capacity symbol of the source paper).

Note: The Lean compiler was not installed in the authoring sandbox; `BioaugmentationHopf.lean`
and its upstream `BioaugmentationHopf.out` log are included verbatim without modification.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615733

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626474
