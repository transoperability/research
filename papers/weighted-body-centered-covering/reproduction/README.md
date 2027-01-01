# Covering Radius of a Body-Centred Lattice in a Diagonal Metric

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

Version: 1.0.10 (27 December 2026)

- `paper/main.pdf` — the paper (17 pages (A4)).
- `verification/verify.py` — pure-stdlib exact rational verifier (`divmod` cleanup, zero floats/divisions/asserts).
- `verification/verify_dominant_and_strict_lb.py` — dominant-weight collapse and strict $>W/16$ verifier.
- `verification/verify_lp_covering.py` — weighted $\ell_p$ edge-reduction and $p=1$ phase transition verifier.
- `verification/verify_sharp_nondom.py` — sharp non-dominant $5W/48$ lower bound verifier (Theorem 6).
- `verification/verify_lp_comparison_and_nondom_inf.py` — sharp $5W/48$ infimum for $n\ge 4$ (Proposition 1) and $\ell_p$ lower bound, dominant-weight collapse, and $\ell_p$–$\ell_q$ comparison verifier (Theorem 7).
- `verification/verify_lp_sharp_nondom.py` — sharp non-dominant $\ell_p$ lower bound (Theorem 8) and $n \ge 4$ infimum (Proposition 2) verifier.
- `verification/verify_lp_trichotomy_and_fptas.py` — sub-unit $0<p<1$ collapse, full $(0,\infty)$ phase trichotomy, extended $\ell_p$–$\ell_q$ comparisons (Theorem 9), coordinate monotonicity, sharp $2^{-p}$-Lipschitz continuity, and $\ell_p$ FPTAS verifier (Theorem 10).

## Replay

Run from this folder:

- `python3 -I -B -W default verification/verify.py`
- `python3 -I -B -O -W default verification/verify.py`
- `python3 -I -B -W default verification/verify_dominant_and_strict_lb.py`
- `python3 -I -B -O -W default verification/verify_dominant_and_strict_lb.py`
- `python3 -I -B -W default verification/verify_lp_covering.py`
- `python3 -I -B -O -W default verification/verify_lp_covering.py`
- `python3 -I -B -W default verification/verify_sharp_nondom.py`
- `python3 -I -B -O -W default verification/verify_sharp_nondom.py`
- `python3 -I -B -W default verification/verify_lp_comparison_and_nondom_inf.py`
- `python3 -I -B -O -W default verification/verify_lp_comparison_and_nondom_inf.py`
- `python3 -I -B -W default verification/verify_lp_sharp_nondom.py`
- `python3 -I -B -O -W default verification/verify_lp_sharp_nondom.py`
- `python3 -I -B -W default verification/verify_lp_trichotomy_and_fptas.py`
- `python3 -I -B -O -W default verification/verify_lp_trichotomy_and_fptas.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25670281
