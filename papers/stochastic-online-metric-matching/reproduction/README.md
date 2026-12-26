# Tighter Constants for Stochastic Online Metric Matching: Tree Metrics, Balanced Two-Point Lower Bound, and Refined Harmonic Summation

Version: `1.0.1`
Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI - TRANSOPERABILITY
Websites: https://www.transoperability.com/ | https://www.transoperability.org/

## Files
- `stochastic-online-metric-matching-1.0.1.pdf`: Compiled 3-page A4 manuscript PDF (pdfTeX).
- `paper.tex`: Complete LaTeX source.
- `verify_metric_matching.py`: Pure standard-library exact rational verifier (`sys` only; zero floats, zero `os`).
- `verify_metric_matching.c`: Matching C verifier (byte-identical output with Python).
- `check_independent_metric.py`: Independent exact rational checker (`--mutate 1..7`).
- `check_independent_metric.out`: Output log from `check_independent_metric.py` (22/22 pass).
- `metric_matching.lean`: Pure `Init` Lean 4 file (binomial identities, closed-form `T_n < 2 b_n`, ratio arithmetic from assumed inequalities; `thm11/thm14/thm16` compare typed-in numbers; Lean 4 compiler not present in packaging environment).
- `out_py.txt`, `out_py_opt.txt`, `out_c.txt`: Captured verification outputs (`FNV1A_64=5904822ca9bb6656`, byte-identical).
- `RUN_RECORD.txt`: Verification run log and AST import audit.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Release history.
- `SHA256SUMS`: SHA-256 digests for all packaged companion files.

## Reproduction
```bash
python3 -I -B verify_metric_matching.py
python3 -O -I -B verify_metric_matching.py
python3 -I -B verify_metric_matching.py --negative 1
python3 -I -B verify_metric_matching.py --negative 2
python3 -I -B verify_metric_matching.py --negative 3
gcc -O2 -Wall -Wextra -o verify_metric_matching_c verify_metric_matching.c && ./verify_metric_matching_c
python3 -I -B check_independent_metric.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614914

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25652387
