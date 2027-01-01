# Minimum exteriors for attached-path sharpness in zero forcing with three and four faults

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper (`1.0.3`).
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
- `verification/verify.py`
- `verification/verify_c5.py`
- `verification/verify_witnesses_pure.py`
- `verification/zk.c`
- `witnesses/W.txt`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_witnesses_pure.py`
- `python3 -I -B -O verification/verify.py`
- `python3 -I -B -O verification/verify_c5.py`
- `clang -O3 -o zk verification/zk.c && ./zk`, likewise `fzf.c`, `ext.c`, `ext_sym.c` (zero-argument C programs; outputs in `verification/VERIFY.log` and `verification/VERIFY_C5.log`)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25817876
