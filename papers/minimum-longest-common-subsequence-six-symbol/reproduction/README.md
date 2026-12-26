# Minimum Longest Common Subsequence of Six-Symbol Permutation Blocks (Version 1.4.2)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Concept DOI:** `doi:10.5281/zenodo.25458203`  
**Previous version (1.4.1):** `doi:10.5281/zenodo.25634025`

This release package documents exact integer finite-search **lower-bound** checks and unconditional **upper-bound** cyclic witnesses for $L(6; m, M)$:
- `verify_q6_12_18.py` -> checks $L(6; 12, 18) \ge 27$ (log carried forward from v1.4.0 with updated tokens; comment header causes log != stdout)
- `verify_q6_row13.py` -> checks $L(6; 13, 13..18) \ge 23..28$ (carried forward with updated tokens)
- `verify_q6_row14.py` -> checks $L(6; 14, 14..18) \ge 25..29$ (carried forward with updated tokens)
- `verify_q6_row15.py` -> checks $L(6; 15, 15..18) \ge 27..30$ (carried forward with updated tokens)
- `verify_q6_row16.py` -> audits $15 \times 18$ table ($16{,}065$ checks) and cyclic upper-bound witnesses; full search log not bundled
- `verify_q6_row17.py` -> audits $16 \times 18$ table ($18{,}360$ checks) and cyclic upper-bound witnesses; full search log not bundled

Matching upper-bound witness pairs are given by the cyclic construction $u = (0,1,2,3,4,5)^m$ against $v$ whose $b$-th block is $(5 + b - j \bmod 6)_{j=0}^{5}$ (`build_cyc_plus`), achieving $\operatorname{LCS} = 27$ at $(12,18)$, $M+10$ through $M+14$ on rows $13$–$17$, and $33$ at $(18,18)$. Upper brackets are therefore unconditional; equality remains conditional only on the stored-table lower-bound searches.

## Reproducibility (re-executed in v1.4.2)
```bash
python3 -I -B verify_q6_row16.py --case audit
python3 -I -B -O verify_q6_row16.py --case audit
python3 -I -B verify_q6_row17.py --case audit
python3 -I -B -O verify_q6_row17.py --case audit
python3 -I -B verify_q6_row16.py --negative     # exits 1
python3 -I -B verify_q6_row17.py --negative     # exits 1
python3 -I -B verify_q6_row17.py --case bogus   # exits 2
```
The four carried-forward checkers take no CLI arguments.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646607
