# Linear Complexity of Binary Legendre Sequences: An Exact Four-Way Mod-8 Dichotomy, Checked on Every Odd Prime Below One Thousand

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/indep_summary.txt`
- `raw/verify_summary.txt`
- `verification/INDEP.log`
- `verification/LEAN.log`
- `verification/LegendreLcMod8.lean`
- `verification/VERIFY.log`
- `verification/indep_legendre_lc.py`
- `verification/lean_scope.md`
- `verification/verify_legendre_lc_mod8.py`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_legendre_lc_mod8.py`
- `python3 -I -B verification/indep_legendre_lc.py`
- `lean -DwarningAsError=true verification/LegendreLcMod8.lean`
