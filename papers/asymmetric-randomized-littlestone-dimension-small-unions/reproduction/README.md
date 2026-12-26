# Asymmetric randomized Littlestone dimension of small unions of intervals

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Version**: `1.0.0` (26 December 2026)

Assumption-change follow-up note generalizing the symmetric randomized Littlestone maximization recurrence $\mathrm{RL}(H)$ to the $p$-biased recurrence $\mathrm{RL}_p(H)$ ($p \in (0,1)$).

## Contents
- `paper/main.tex`, `paper/main.pdf`: Research note.
- `verification/verify_asymmetric_rl_unions.py`: Read-only pure exact rational/integer verifier (`fractions.Fraction`, no `os` import, no file writes, 450 checks, 0 failures).
- `witnesses/asymmetric_rl_unions_witnesses.json`: Exact rational witness table for $p \in \{1/3, 1/2, 2/3\}$ and $0 \le m \le 8$.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducibility
Run with Python 3:
```bash
python3 -I -B verification/verify_asymmetric_rl_unions.py
python3 -I -B -O verification/verify_asymmetric_rl_unions.py
```
Build PDF deterministically:
```bash
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643102
