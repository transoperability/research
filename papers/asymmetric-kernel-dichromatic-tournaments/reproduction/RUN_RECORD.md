# Run record — version 1.0.0, 15 December 2026

Fresh unpack of `asymmetric-kernel-dichromatic-tournaments-1.0.0.zip` into an empty directory.

| Step | Result | Details / Last line |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 6/6 OK (all files except `SHA256SUMS`) |
| `python3 -I -B verification/verify_dichromatic_tournaments.py` | PASS | `DICHROMATIC_TOURNAMENT_PASS tournaments_n1_6=33867 max_n1_6=[1, 1, 1, 2, 2, 2] sharp_n1_15=OK case2_n8_sizes=[2, 4, 8] circulants_n5_13=220 max_circ_tau=3/7 neg_ctrls=3/3 ast_audit=OK` |
| `python3 -I -B -O verification/verify_dichromatic_tournaments.py` | PASS | Identical stdout (0-byte diff vs. `-I -B`) |
| `pdflatex main.tex` (3 passes) | PASS | `CLEAN_TEX_LOG` (0 warnings, 0 overfulls, 0 errors; 6 pages, A4) |
