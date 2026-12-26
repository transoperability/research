# Run record — version 1.0.2, 14 December 2026

| Step | Result | Scope / Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 12/12 OK |
| python3 -I verification/verify_torus_shuffle_v1.py | PASS | ALL_VERIFIED n2_tmix=6 n3_tmix_ptilde=12 n3_tmix_p=23 lam2_poly=x2-7x-24 min_eval=-1/2 odd_girth=3,5,7 |
| python3 -I -B verification/verify_odd_girth_equality.py | PASS | ODD_GIRTH_EQUALITY_PASS n3_seqs=12 n3_undir=6 n5_seqs=20 n5_undir=10 |
| python3 -I -B -O verification/verify_odd_girth_equality.py | PASS | ODD_GIRTH_EQUALITY_PASS n3_seqs=12 n3_undir=6 n5_seqs=20 n5_undir=10 |
| Tectonic | PASS | paper/main.tex |
| Lean 4.35.0 | PASS | verification/TorusShuffleMixing.lean, three arithmetic implications only |

The checks with assertions enabled use Python 3.12.13, NumPy 2.5.4 and SciPy 1.18.1. The optimized mode compares output only. The two appendix listings were also run with assertions enabled. Their printed SHA-256 digests match the source listings including the final line break.
