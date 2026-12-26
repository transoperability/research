# Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary Linear Star Quotients

Version 1.0.3 (23 December 2026)

## Contents
- `paper.pdf`: Revised manuscript (10 pages, A4).
- `paper.tex`: LaTeX source.
- `verify_intake_flag07.py`: Pure Python standard library exact F2 verifier (8/8 test groups).
- `verify_thm6_prime_m2.py`: Pure Python standard library exact F2 verifier for Theorem 7 (`m=2` exact classification).
- `out_std.txt`, `out_opt.txt`, `thm6p_std.txt`, `thm6p_opt.txt`: Dual-mode reference outputs.
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
From the archive root directory:
```sh
python3 -I -S -B -W error verify_intake_flag07.py
python3 -I -S -B -O -W error verify_intake_flag07.py
python3 -I -S -B -W error verify_thm6_prime_m2.py
python3 -I -S -B -O -W error verify_thm6_prime_m2.py
```
All runs exit with code `0`, emit zero warnings or stderr bytes, and produce byte-identical stdout across standard and `-O` modes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648060
