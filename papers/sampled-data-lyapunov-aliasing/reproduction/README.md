# Sampled-Data Lyapunov Inequalities: Aliasing Obstruction and Non-Normal Stein Gap

- **Version:** 1.0.0 (December 24, 2026)
- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326
- **Subject:** Systems and Control (`eess.SY`), Dynamical Systems (`math.DS`)

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled 6-page A4 manuscript.
- `verification/verify_lyapunov_aliasing.py` — Pure stdlib exact-rational/integer verifier (`SUMMARY 20/20 ALL_PASS`).
- `verification/check20.py` — Independent exact-rational cross-check for the benchmark matrix and aliasing witness.
- `proof_files/LyapunovAliasingProof.lean` — Companion pure-`Init` Lean 4 formalization (reference; not re-compiled in the build environment for this release).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_lyapunov_aliasing.py
python3 -I -B verification/check20.py
pdflatex -interaction=nonstopmode paper/main.tex   # run 3 passes
sha256sum -c SHA256SUMS
```

## Notes

- Target paper: Kewei Winston Liu, Ikumi Banno, Riku Funada, and Shun-ichi Azuma, *Sampled-Data-Based Characterization of Lyapunov Inequalities for Stability Analysis*, arXiv:2612.25567v1 (15 Dec 2026).
- Aliasing reference: Zuogon Yue, Johan Thunberg, and Jorge Gonçalves, *Inverse Problems for Matrix Exponential in System Identification: System Aliasing*, arXiv:1605.06973v1 (23 May 2016).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25579102
