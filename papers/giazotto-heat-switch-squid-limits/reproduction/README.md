# Exact Circuit Laws and SQUID Loop-Inductance Limits for Complementary Photonic Heat Switches

Version: `1.0.1` (December 25, 2026)
Author: Henry Chan Jung — B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`) · ORCID `0009-0007-6512-3326`
Concept DOI: `10.5281/zenodo.25615709`
Previous version (v1.0.0): `10.5281/zenodo.25615710`

## Contents

- `paper/main.pdf`, `paper/main.tex` — Manuscript PDF and LaTeX source.
- `evidence/verify_giazotto_heat_switch.py` — Read-only, stdlib-only exact rational verifier (`17/17 PASS`). Note: legacy gate print labels `Eq. F1` and `true d_eff` refer to arXiv:2612.33485v1 Eq. (54) and the zero-circulating-current curvature ratio $d_{\mathrm{eff}}(d,\beta_L,\delta)$ (physical for $\beta_L < \beta_L^*(d)$), respectively.
- `evidence/GiazottoHeatSwitch.lean` — Pure `Init` Lean 4.35 algebraic check file (5 theorems covering the polynomial identities underlying Theorems 1, 3, and 4 and the rational landmarks of Proposition 2).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

Run the exact rational verifier in dual mode:

```bash
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py
python3 -I -S -B -O -W error evidence/verify_giazotto_heat_switch.py
```

Negative-control and mutation checks (all exit with status `1`):

```bash
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --negative
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --mutate 1
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --mutate 2
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --mutate 3
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --mutate 4
python3 -I -S -B -W error evidence/verify_giazotto_heat_switch.py --mutate 5
```

Note: `--mutate 5` tests rejection of an undeclared mutation ID rather than a mathematical mutation.

Note on Lean verification: the Lean 4.35 file was checked in an external Lean 4.35 environment during preparation; no local Lean binary is required to run the Python verifier.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25631401
