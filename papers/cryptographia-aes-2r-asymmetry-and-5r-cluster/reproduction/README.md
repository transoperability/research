# Exact probabilities for eight two-round AES column pairs and a five-round trail prefix

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `DISCOVERY.md`
- `GIANTS.md`
- `verification/aes_5r_cluster_921439.cpp`
- `verification/aes_medp2_2to3_exact.cpp`
- `verification/aes_medp2_4to1_exact.cpp`
- `verification/aes_medp2_exact.cpp`
- `verification/verify_aes_2r_asymmetry_and_5r_trail.py`

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B -O verification/verify_aes_2r_asymmetry_and_5r_trail.py`
- `c++ -O3 -std=c++17 verification/aes_5r_cluster_921439.cpp -o /tmp/aes_5r_921439 && /tmp/aes_5r_921439`
