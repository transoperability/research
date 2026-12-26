# Run Record — Version 1.0.0

- **Date:** 2026-12-24 (KST)
- **Verifier command 1:** `python3 -I -S -B -W error verification/verify_lyapunov_aliasing.py`
  - Exit code: `0`
  - Result: `SUMMARY 20/20 ALL_PASS`
- **Verifier command 2:** `python3 -I -B verification/check20.py`
  - Exit code: `0`
  - Key outputs:
    - `alpha(A) in (-1.417781,-1.417780): True`
    - `P1 minors: (Fraction(5, 1), Fraction(2499, 100), Fraction(61967, 500))  match: True`
    - `P2 minors: (Fraction(10, 1), Fraction(1241, 25), Fraction(24511, 100))  match: True`
    - `-(A'^T P + P A') det = -211841/625`
- **LaTeX build:** 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
  - Exit code: `0`
  - Output: 6 pages, A4 (`595.276 x 841.89 pts`), `334,858` bytes
  - Warnings / overfull hboxes: none (`0`).
- **Lean 4 file:** `proof_files/LyapunovAliasingProof.lean` included for reference; not re-compiled in the build environment for this release.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25579102
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
