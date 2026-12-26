# Sharper price-of-anarchy constants in markets for lemons

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326
Version: 1.0.1 (25 December 2026)

- `paper/main.pdf` — the paper (10 pages A4, Version 1.0.1).
- `paper/main.tex` — LaTeX source.
- `verification/verify_lemons_poa.py` — pure Python standard-library exact rational verifier (zero floats, zero `assert`, zero `try`, zero syntactic `/` or `//`, read-and-print only).
- `certificates/lemons_poa_certificates.lean` — Lean 4.35 pure-`Init` algebraic certificate (13 theorems, zero `sorry` tokens confirmed by text inspection; carried over unchanged from v1.0.0; SHA-256 `5ae392292d29c5bfa5437c14f704f0df1425219ae9f2cb19455acbe5f6ddb8c0`).

## Replay

Run from this folder:

- `python3 -I -S -B -W error verification/verify_lemons_poa.py`
- `python3 -I -S -B -W error -O verification/verify_lemons_poa.py`
- `python3 -I -S -B -W error verification/verify_lemons_poa.py --negative` (exits with status 1)

Concept DOI: https://doi.org/10.5281/zenodo.25546810
Previous v1.0.0 archive: https://doi.org/10.5281/zenodo.25546812

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617797
