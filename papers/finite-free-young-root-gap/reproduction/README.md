# Finite Free Young Inequalities for Root-Gap Densities

**Author:** Henry Chan Jung (B2AGI, TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Web:** https://transoperability.com | https://transoperability.org  
**Version:** 1.0.0 (December 2026)

## Overview

This archive contains the manuscript, LaTeX source, figure-generation script, and standalone exact-rational verification programs for *Finite Free Young Inequalities for Root-Gap Densities: The Heat Flow in Every Degree and Arbitrary Convolution in Degree Three*.

The paper resolves the finite free Young inequality question for root-gap densities raised in J. Garza-Vargas, N. Srivastava, and Z. Stier, *Finite Free Information Inequalities* (arXiv:2602.15822v2, Remark 7.4) in two regimes:

1. **Heat flow in every degree $n \ge 2$:** Along $p_t = p \boxplus_n H_n^{(t)}$, the $m$-step root-gap sums satisfy weak supermajorization $s_m(p_t) \succ^w s_m(p)$ for all $1 \le m \le n-1$, yielding $\|\rho_{p_t}\|_p \le \|\rho_p\|_p$ for every $1 \le p \le \infty$ (and in the $n \to \infty$ limit, the free Young inequality $\|\rho_{\mu \boxplus \sigma_t}\|_p \le \|\rho_\mu\|_p$).
2. **Arbitrary convolution in degree $n = 3$:** For all real-rooted monic cubics $p, q$, $g(p \boxplus_3 q) \succ^w g(p)$ and $\|\rho_{p \boxplus_3 q}\|_p \le \|\rho_p\|_p$ for every $1 \le p \le \infty$.
3. **Sharp separation from pointwise order-statistic dominance:** Explicit rational cubic witnesses show that individual largest gaps can strictly decrease under both the heat flow ($\dot g_1(0) = -33/56 < 0$) and arbitrary cubic convolution ($g_{(2)}^2 : 49 \to 38$), so weak supermajorization is strictly required.

## Contents

- `Jung_2026_finite-free-young-root-gap_1.0.0.pdf` — Compiled manuscript (A4, 7 pages, 415,108 bytes).
- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/fig1_gap_supermajorization.pdf` — Vector Figure 1 included in `main.tex`.
- `src/verify_finite_free_young.py` — Pure standard-library Python exact-rational (`fractions.Fraction`, zero floats) verifier.
- `src/verify_finite_free_young.c` — Standalone C exact-rational (`__int128`) verifier.
- `src/FiniteFreeYoung.lean` — Auxiliary Lean 4 file (pure `Init`, encoding cleared-denominator algebraic identities and rational witnesses; not locally compiled in this build environment).
- `raw/make_fig1.py` — Script that reproduces `paper/fig1_gap_supermajorization.pdf`.
- `RUN_RECORD.txt` — Exact build metadata and verification command log.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all files in this directory.

## Quick Verification

```bash
python3 -I -B src/verify_finite_free_young.py
python3 -I -B -O src/verify_finite_free_young.py
python3 -I -B src/verify_finite_free_young.py --negative   # expected exit 1 (4/4 caught)

gcc -O3 -Wall -Wextra -Werror src/verify_finite_free_young.c -o /tmp/v_ffy_O3 && /tmp/v_ffy_O3
gcc -O1 -g -fsanitize=undefined -Wall -Wextra -Werror src/verify_finite_free_young.c -o /tmp/v_ffy_ubsan && /tmp/v_ffy_ubsan
/tmp/v_ffy_O3 --negative                                   # expected exit 1 (4/4 caught)

sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616709
