# Cyclic allocations for eight agents and covering bounds for binary goods

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/cyclic_g16_w9_s16.cnf`
- `certificates/cyclic_g16_w9_s16.drat`
- `certificates/cyclic_g19_w10_s19.cnf`
- `certificates/cyclic_g19_w10_s19.drat`
- `certificates/cyclic_g21_w11_s21.cnf`
- `certificates/cyclic_g21_w11_s21.drat`
- `certificates/cyclic_g23_w12_s23.cnf`
- `certificates/cyclic_g23_w12_s23.drat`
- `certificates/cyclic_g25_w13_s24.cnf`
- `certificates/cyclic_g25_w13_s24.drat`
- `certificates/cyclic_g26_w13_s25.cnf`
- `certificates/cyclic_g26_w13_s25.drat`
- `certificates/drat_certs_summary.json`
- `certificates/pair_cover_duals.json`
- `inputs/PRESEAL.sha256`
- `inputs/SHA256SUMS`
- `verification/generate_oikos_artifacts.py`
- `verification/verify_oikos_ef1_eq1.py`
- `witnesses/witness_ag42_cover30.json`
- `witnesses/witness_fig1.json`
- `witnesses/witness_z8_all629.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_oikos_ef1_eq1.py`
- `sh -c 'for c in certificates/*.cnf; do drat-trim "$c" "${c%.cnf}.drat" || exit 1; done'`
- `python3 -I -B verification/verify_oikos_ef1_eq1.py`
