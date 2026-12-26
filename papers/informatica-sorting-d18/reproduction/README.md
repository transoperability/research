# Depth and size bounds for fixed prefixes of 18-input sorting networks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `PREDICTIONS.md`
- `certificates/L5_d10.drat`
- `certificates/L5_d10.lrat`
- `certificates/L6_d10.drat`
- `certificates/L6_d10.lrat`
- `certificates/L7_d11_sz77.drat`
- `certificates/L7_d11_sz77.lrat`
- `certificates/L8_d12_sz76.drat`
- `certificates/L8_d12_sz76.lrat`
- `certificates/mapping_sorting_d18_v1.md`
- `certificates/sort_n5_d4.drat`
- `certificates/sort_n5_d4.lrat`
- `certificates/sort_n6_d4.drat`
- `certificates/sort_n6_d4.lrat`
- `certificates/sort_n7_d5.drat`
- `certificates/sort_n7_d5.lrat`
- `certificates/sort_n8_d5.drat`
- `certificates/sort_n8_d5.lrat`
- `certificates/sorting_d18_proof.md`
- `inputs/L5_d10.cnf`
- `inputs/L6_d10.cnf`
- `inputs/L7_d11_sz77.cnf`
- `inputs/L8_d12_sz76.cnf`
- `inputs/sort_n5_d4.cnf`
- `inputs/sort_n6_d4.cnf`
- `inputs/sort_n7_d5.cnf`
- `inputs/sort_n8_d5.cnf`
- `verification/verify_sorting_d18_20261201.py`
- `witnesses/witnesses_sorting_d18.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_sorting_d18_20261201.py`
- `python3 -I -B verification/verify_sorting_d18_20261201.py`
- `drat-trim inputs/L6_d10.cnf certificates/L6_d10.drat`
- `drat-trim inputs/L5_d10.cnf certificates/L5_d10.drat`
- `drat-trim inputs/L7_d11_sz77.cnf certificates/L7_d11_sz77.drat`
- `drat-trim inputs/L8_d12_sz76.cnf certificates/L8_d12_sz76.drat`
