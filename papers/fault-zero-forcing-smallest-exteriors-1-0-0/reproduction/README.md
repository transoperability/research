# Minimum exteriors for attached-path sharpness in zero forcing with three and four faults

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/SEAL_K4.md`
- `inputs/SEAL_MIN_EXTERIOR_2K3.md`
- `raw/crosscheck.txt`
- `raw/k3_sweep.txt`
- `raw/k4_sweep.txt`
- `raw/n2_7_t5_r8r9.txt`
- `raw/n6_t4_r6r7.txt`
- `raw/n7_t4_r6r7.txt`
- `raw/n8_t5_r8r9.txt`
- `raw/n9_t5_r8r9_all.txt`
- `verification/VERIFY.log`
- `verification/VERIFY_C5.log`
- `verification/ext.c`
- `verification/ext_sym.c`
- `verification/fort.c`
- `verification/fzf.c`
- `verification/run9.sh`
- `verification/sweep.sh`
- `verification/verify.py`
- `verification/verify_c5.py`
- `verification/zk.c`
- `witnesses/W.txt`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify.py`
- `python3 -I -B -O verification/verify.py`
- `python3 -I -B -O verification/verify.py`
- `python3 -I -B -O verification/verify_c5.py`
