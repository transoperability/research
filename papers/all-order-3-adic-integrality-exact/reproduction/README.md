# All-Order 3-Adic Integrality, Exact 2-Adic Coupling, Mod-8 Periodicity, and a 3-Adic Kummer Law for the Odd-Cycle Luce-Mixture Laurent Tower

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- Websites: https://www.transoperability.com/ · https://www.transoperability.org/
- Version: 1.0.0 (19 December 2026)

## Contents
- `paper/main.pdf` — 4-page A4 manuscript
- `paper/main.tex` — LaTeX source
- `paper/fig_adic_laws.pdf` — 2-panel vector figure
- `verification/verify_adic_laws.py` — standalone read-only Python 3.9+ verifier (stdlib only: `fractions`, `math`, `sys`, zero floats, zero asserts)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducibility
```bash
python3 -I -B verification/verify_adic_laws.py
python3 -I -B -O verification/verify_adic_laws.py
python3 -I -B verification/verify_adic_laws.py --negative-control neg1
python3 -I -B verification/verify_adic_laws.py --negative-control neg2
python3 -I -B verification/verify_adic_laws.py --negative-control neg3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404820
