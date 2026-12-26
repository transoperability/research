# Run record — version 1.0.3, 14 December 2026

Fresh unpack verification of `mathematica-lingua-ponfa-quadratic-superexp-1.0.3.zip` into an empty directory.

| Step | Result | Last line |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 12/12 OK; exact file-set match |
| `python3 -I -B verification/verify_ponfa_quadratic.py` | PASS | `PONFA_QUADRATIC_PASS product_s3to7=5/5 s5_card=288>251 s7_card=43200>3431 s7_len=32 beats_bc_s5to30=26/26 negative_control=3/3` |
| `python3 -I -B -O verification/verify_ponfa_quadratic.py` | PASS | `PONFA_QUADRATIC_PASS product_s3to7=5/5 s5_card=288>251 s7_card=43200>3431 s7_len=32 beats_bc_s5to30=26/26 negative_control=3/3` |
| `python3 -I -B verification/verify_ponfa_upper_bound.py` | PASS | `PONFA_UPPER_PASS witness_s3to7=5/5 two_factor_L2_s1to7=7/7 ratio_strict_below_3_4_s3to500=498/498 card_ub_s3to30=28/28 bc_ub_s1to30=30/30 edge_cases=2/2` |
| `python3 -I -B -O verification/verify_ponfa_upper_bound.py` | PASS | `PONFA_UPPER_PASS witness_s3to7=5/5 two_factor_L2_s1to7=7/7 ratio_strict_below_3_4_s3to500=498/498 card_ub_s3to30=28/28 bc_ub_s1to30=30/30 edge_cases=2/2` |
| Tectonic | PASS | Compiled from paper/main.tex |

## Baseline preservation
- Published baseline v1.0.2 (`doi:10.5281/zenodo.25079402`, concept DOI `doi:10.5281/zenodo.25022757`) files `verification/verify_ponfa_quadratic.py`, `raw/RUN_PONFA_QUADRATIC.txt`, `raw/THEOREM_PONFA_QUADRATIC.md`, `witnesses/verification.log`, and `witnesses/baseline.sha256` are preserved byte-for-byte.
