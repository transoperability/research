# Exclude multiplicity extrema of the Dobbertin APN function in dimensions 5,10,15,20,25

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `DISCOVERY.md`
- `GIANTS.md`
- `verification/dobbertin_exclude_fwht.cpp`
- `verification/verify_dobbertin_n5_n10_exact.py`

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B -O verification/verify_dobbertin_n5_n10_exact.py`
- `c++ -O3 -std=c++17 verification/dobbertin_exclude_fwht.cpp -o /tmp/dob_n25 && /tmp/dob_n25 5`
