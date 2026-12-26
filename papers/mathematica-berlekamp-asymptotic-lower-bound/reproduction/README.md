# Soft rounding raises the Brown–Spencer lower bound for the Gale–Berlekamp switching game

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326
Version: 1.0.4 (Previous version: 10.5281/zenodo.25546749; concept DOI: 10.5281/zenodo.24748766)

- `paper/main.pdf` — the paper (Version 1.0.4).
- `paper/main.tex` — LaTeX source.
- `certificates/BerlekampAsymptoticLower.lean` — Lean 4 certificate (unchanged from 1.0.2).
- `inputs/REPORT.md` — proof notes.
- `raw/observe_soft_rounding.py` — observation script (Monte Carlo examples, requires `numpy` and `scipy`; not used in proof).
- `raw/observe_soft_rounding_output.txt` — observation output.
- `verification/verify_berlekamp_lb_20261202.py` — pure-stdlib rational verifier (read-only against archived JSON counts).
- `verification/verify_berlekamp_finite_asymptotic_v2.py` — pure-stdlib companion verifier with outward (ceiling) decimal formatting for printed upper bounds.
- `witnesses/berlekamp_lb_certificates.json` — archived certificate counts and metadata.

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B verification/verify_berlekamp_lb_20261202.py`
- `/usr/bin/python3 -I -B -O verification/verify_berlekamp_lb_20261202.py`
- `/usr/bin/python3 -I -B verification/verify_berlekamp_finite_asymptotic_v2.py`
- `/usr/bin/python3 -I -B -O verification/verify_berlekamp_finite_asymptotic_v2.py`

Concept DOI: https://doi.org/10.5281/zenodo.24748766 · Previous version (1.0.3): https://doi.org/10.5281/zenodo.25546749

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25601734
