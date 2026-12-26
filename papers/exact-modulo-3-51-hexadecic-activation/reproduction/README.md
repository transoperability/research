# Exact Modulo $3^{51}$ Hexadecic Activation of the Generating Series $y(\sigma)$

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
Date: December 25, 2026  
Version: 1.0.1

## Overview
This package establishes the exact modulo $3^{51}$ reduction of $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$, opening the three-level pure-hexadecic plateau $3^{51}$–$3^{53}$ where $m = 16$ activates for the first time (ending at $3^{53}$ because $v_3(c_{17}) = 50$ enters at $3^{54}$).

## Contents
- `paper/main.tex` — LaTeX manuscript (4 pages, A4)
- `paper/main.pdf` — Compiled PDF
- `paper/generate_fig.py` — Vector figure generator
- `paper/fig1_hexadecic_3p51.pdf` — Two-panel ablation & support figure
- `verification/verify_mod2153693963075557766310747_hexadecic.py` — Read-only pure-stdlib Python verifier (77 checks, built-in `--mutate {1,2,3}` and `--negative`, strict CLI exit `2`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod2153693963075557766310747_hexadecic.py
python3 -I -B -O verification/verify_mod2153693963075557766310747_hexadecic.py
python3 -I -B verification/verify_mod2153693963075557766310747_hexadecic.py --mutate 1
```
Expected normal output: `passed=77 failed=0` with 0-byte diff between standard and optimized modes.

Base-block values ($k \in \{366,367,368\}$) are verified directly against the $N = 368$ power-series recurrence. Twin repunit tower values ($31 \le m \le 39$) are produced by the quadratic shift evaluator; their exactness modulo $3^{51}$ is conditional on the omitted higher-order shift terms vanishing modulo $3^{51}$.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540740

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618981
