# Changelog

## 1.0.0 (2026-12-19)
- Lifted the exact quadratic perturbation law of the odd-cycle Luce-mixture Laurent tower from mod 6561 (3^8) to mod 19683 (3^9).
- Verified degree-8 truncation persists mod 19683 (S_9, S_10, S_11 all contribute 0 mod 19683).
- Established exact valuation v_3(y_2554) = 8 at the smallest doubly-vanishing excess-5 block (q'=1, m=851).
- Documented third-digit symmetry breaking on q' = 9r+1 (0 <= r < 18): d_2 in {0,1} lock at v_3 = 8, while d_2 = 2 vanishes to v_3 >= 9 (first at q'=19, m=13973, k=41920).
- Implemented fast Granville-Lucas unit-factorial verifier (31/31 checks, 0.043 s runtime, 3/3 negative mutations exit 1).
