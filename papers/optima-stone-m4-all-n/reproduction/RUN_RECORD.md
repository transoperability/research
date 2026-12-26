# Run record — version 1.0.6, 15 December 2026

Clean-room verification of `optima-stone-m4-all-n-1.0.6.zip`.

| Step | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 15/15 OK; file set matches manifest |
| `verification/verify_stone_m4.py` (`-I -B` & `-I -B -O`) | PASS | `SUMMARY: 16/16 PASS` |
| `verification/verify_stone_m4_exact_v2.py` (`-I -B` & `-I -B -O`) | PASS | `STONE_M4_EXACT_V2_PASS checks=28 fails=0 four_cycles=4 even_higher_orders=2` |
| `verification/verify_stone_m4_3x3_v3.py` (`-I -B` & `-I -B -O`) | PASS | `STONE_M4_3X3_V3_PASS checks=27 fails=0 signed_classes=4 patterns_per_class=80 surviving_3x3=44 ast=0/0/0/0/0` |
| `verification/verify_stone_m4_all_minors_v4.py` (`-I -B` & `-I -B -O`) | PASS | `STONE_M4_ALL_MINORS_V4_PASS checks=31 fails=0 signed_classes=4 surv_3x3=44 surv_all=0 ast=0/0/0/0/0/0/0` |
| `verification/verify_stone_m4_v5.py` (`-I -B` & `-I -B -O`) | PASS | `STONE_M4_V5_PASS checks=16 fails=0 sep_4x4=8/16 sep_5x5_d0=28/52 sep_both=0/0 ast=0/0/0/0/0/0/0` |
| `verification/verify_stone_m4_v6.py` (`-I -B` & `-I -B -O`) | PASS | `STONE_M4_V6_PASS checks=149 fails=0 cycles=4 pairs_per_cycle=6400 d21_nz_survivors=0 ast=0/0/0/0/0/0/0/0` |
| `verification/StoneM4AllN.lean` | NOT RE-RUN | Preserved byte-for-byte from `1.0.1`; `lean` binary absent in Python-only environment |
| `pdflatex main.tex` (3 passes) | PASS | 0 warnings, 0 overfull/underfull hboxes, 15 pp. US Letter |
