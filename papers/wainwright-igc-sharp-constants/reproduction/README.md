# Exact Constants, Parity Sharpness, and Reference-Scaling Analysis for Interaction Growth Complexity in Product-Reference Discrete Diffusion

Version: 1.0.0 (December 24, 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ | https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf` — 6-page A4 manuscript.
- `verification/verify_wainwright_2608_28949.py` — Exact rational release verifier (60/60 checks, dual-mode identical, `FNV1A_64=1ded5fe6c0b2c836`).
- `verification/verify_wainwright_2608_28949.c` — ISO C99 port (compile with `-std=c99 -O2 -Wall -Wextra -Wno-format-truncation`; byte-identical stdout to Python).
- `verification/check_independent_wainwright_igc.py` and `.out` — Independent floating-point checker rebuilding G, TC, DTC from eqs. (1a), (20a)–(20b), (22b) of arXiv:2608.28949v1 (31/31 PASS, 65 random 2–3-bit laws, mutations 1–5 all rejected with exit code 1).
- `proof_files/wainwright_2608_28949_igc_sharp_constants.lean` — 16 pure-Init Lean 4 integer algebra theorems (Theorem 16 comment updated to match the Ensemble A tie vs. absorbing; no Lean binary was present in the build sandbox, so Lean replay was not re-executed here).

## Verification Notes
- Lean covers integer algebra only; it does not compute G, TC, or DTC.
- Ensemble A/B expansions are formal leading-order asymptotics (no rigorous remainder proofs; candidate `delta^(3/2)` term unchecked).
- Repetition-code lower bound `c_DTC >= 1` is recorded as numerical evidence only.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25589899
