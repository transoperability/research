# Recursive teaching dimension at most three for binary classes of VC dimension at most two on at most eight points

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/p36_n4.drat`
- `certificates/p36_n5.drat`
- `certificates/p36_n6.drat`
- `inputs/c36_n4.cnf`
- `inputs/c36_n5.cnf`
- `inputs/c36_n6.cnf`
- `inputs/c36_n7.cnf`
- `inputs/rtd_vcd2_encode.py`
- `inputs/rtd_vcd2_n8_rtd4.cnf`
- `raw/PROOFS.tsv`
- `raw/run36_n4_7_verify.txt`
- `raw/verify_248_log.txt`
- `verification/check_rtd_small.py`
- `verification/clause_audit.py`
- `verification/clause_audit_report.json`

## Replay

Run from this folder:

- `python3 -I -B verification/check_rtd_small.py`
- `python3 -I -B verification/check_rtd_small.py`
- `drat-trim inputs/c36_n4.cnf certificates/p36_n4.drat -t 600 | tr '\r' '\n'`
- `drat-trim inputs/c36_n5.cnf certificates/p36_n5.drat -t 600 | tr '\r' '\n'`
- `drat-trim inputs/c36_n6.cnf certificates/p36_n6.drat -t 600 | tr '\r' '\n'`
- `python3 -I -B verification/check_rtd_small.py`
