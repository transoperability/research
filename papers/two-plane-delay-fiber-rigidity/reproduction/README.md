# Continuum Time-Delay Rigidity and Exponential Instability in Two-Plane Gravitational Lensing

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.3 (December 2026)
- **Previous version:** https://doi.org/10.5281/zenodo.25614281 (v1.0.2; concept: https://doi.org/10.5281/zenodo.25527905)

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled A4 PDF (revised following post-release review of Version 1.0.2).
- `verification/verify_delay_fiber_rigidity.py`: Pure standard-library (`fractions`, `math`, `sys`), zero-float, read-only verifier (byte-identical to Versions 1.0.1 and 1.0.2) certifying the degree-9 two-Plummer $S_9$ monodromy over $\mathbb{F}_{65537}$, common-pole scaling obstruction, real sign brackets, B\'ezout--Rolle lag counts, Bernstein $(1-x)^3$ quotient and tail bounds, four negative controls (including the $a = -1$ root-of-unity counterexample of Remark 1), and a `--negative` CLI failure-mode check (exit status `2`).
- `CITATION.cff`: Machine-readable citation metadata (CFF 1.2.0).
- `CHANGELOG.md`: Summary of revisions from Version 1.0.2 to Version 1.0.3.
- `RUN_RECORD.md`: Build and verification replay record.
- `SHA256SUMS.txt`: SHA-256 manifest of all archived files.

## Verification Replay

```bash
python3 -I -S -B -W error verification/verify_delay_fiber_rigidity.py
python3 -O -I -S -B -W error verification/verify_delay_fiber_rigidity.py
python3 -I -S -B -W error verification/verify_delay_fiber_rigidity.py --negative
sha256sum -c SHA256SUMS.txt
```

Concept DOI: https://doi.org/10.5281/zenodo.25527905

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649403
