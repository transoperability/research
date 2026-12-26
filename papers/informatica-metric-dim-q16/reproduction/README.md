# A ten-row detecting matrix for the 16-dimensional hypercube and seven lower-bound refutations

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `PREDICTIONS.md`
- `certificates/mapping_metric_dim_q16_v1.md`
- `certificates/md_2_3.drat`
- `certificates/md_2_3.lrat`
- `certificates/md_3_4.drat`
- `certificates/md_3_4.lrat`
- `certificates/md_3_5.drat`
- `certificates/md_3_5.lrat`
- `certificates/md_4_6.drat`
- `certificates/md_4_6.lrat`
- `certificates/md_sym_5_7.drat`
- `certificates/md_sym_5_7.lrat`
- `certificates/md_sym_5_8.drat`
- `certificates/md_sym_5_8.lrat`
- `certificates/md_sym_6_9.drat`
- `certificates/md_sym_6_9.lrat`
- `certificates/metric_dim_q16_proof.md`
- `inputs/md_2_3.cnf`
- `inputs/md_3_4.cnf`
- `inputs/md_3_5.cnf`
- `inputs/md_4_6.cnf`
- `inputs/md_sym_5_7.cnf`
- `inputs/md_sym_5_8.cnf`
- `inputs/md_sym_6_9.cnf`
- `verification/verify_metric_dim_q16_20261201.py`
- `witnesses/witnesses_metric_dim_q16.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_metric_dim_q16_20261201.py`
- `python3 -I -B verification/verify_metric_dim_q16_20261201.py`
- `drat-trim inputs/md_2_3.cnf certificates/md_2_3.drat`
- `drat-trim inputs/md_3_4.cnf certificates/md_3_4.drat`
- `drat-trim inputs/md_3_5.cnf certificates/md_3_5.drat`
- `drat-trim inputs/md_4_6.cnf certificates/md_4_6.drat`
- `drat-trim inputs/md_sym_5_7.cnf certificates/md_sym_5_7.drat`
- `drat-trim inputs/md_sym_5_8.cnf certificates/md_sym_5_8.drat`
- `drat-trim inputs/md_sym_6_9.cnf certificates/md_sym_6_9.drat`
