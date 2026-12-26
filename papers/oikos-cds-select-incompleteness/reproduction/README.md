# Greedy clip-set selection fails at a three-bank inverter stall in CDS clearing

Version `1.0.2-rc2` (private revision candidate over published `v1.0.1`, Zenodo `doi:10.5281/zenodo.24984996`).

Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, https://www.transoperability.com/, https://www.transoperability.org/).

## Summary of 1.0.2-rc2 changes

- **Page-1 bank-0 forcing proof**: Presents the exact one-line dual bound `52*xi_0 + 49*xi_2 >= 81/500` (from `158*U_1 + 52*L_0 + 49*L_2 + (499/10)*(r_0 >= 19/50)`) directly on Page 1, showing why every Phase-1 optimum has `xi_0 > 0` (`81/26000` vs `>= 81/24500` when `xi_0 = 0`, strict gap `243/1274000`).
- **Parametric tolerance ranges & blocking constraints (Section 4.1, Proposition 1)**: Separately derives and verifies:
  - Round-2 stall regime: `0 < E <= 30/259` (`~0.115830`, blocked by bank-1 `Psi_1(l(E)) = 1`);
  - Positive dual-margin range: `0 < E < 355/3469` (`~0.102335`), where `Delta(E) = (355 - 3469*E)/50 > 0` and bank `0` is forced on every Phase-1 optimum;
  - Unique feasible clip-set range (`F(E) = {{2}}`): `70/851 < E < 355/3469` (`~0.082256 < E < 0.102335`, width `59275/2952119 ~ 0.020079`), blocked from below at `70/851` by `140*U_1 + 50*L_2 + 87*(r_0 >= 1-E) + 104*(r_2 >= l_2(E))` admitting `{0}`, and from above at `355/3469` by `Delta(E) = 0` admitting `empty`.
- **Standalone rational verifier**: Adds `verification/verify_e10_tolerance_ranges.py` (101 exact `Fraction` checks, zero floats, zero `assert` statements, zero division operators, passing under `-I -B` and `-I -B -O`).
- **Metadata & archive alignment**: Updates Appendix A archive/script filenames and applies institutional metadata (`.com` before `.org`, `B2AGI · TRANSOPERABILITY`, four common keywords).

## Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_cds_select_20261203_v2.py
python3 -I -B verification/verify_e10_tolerance_ranges.py
python3 -I -B -O verification/verify_e10_tolerance_ranges.py
```

The Lean 4 module `verification/CdsSelectObstruction.lean` is preserved byte-identical from `v1.0.1` (Lean 4.35.0 replay: `lean -DwarningAsError=true verification/CdsSelectObstruction.lean`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25243500
