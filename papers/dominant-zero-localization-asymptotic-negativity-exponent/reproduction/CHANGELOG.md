# Changelog

## Version 1.0.1 (2027-01-01)

- Upgraded disk dominance on `|z| <= 0.95` and all-`n` negativity from numerical winding evidence to Theorem 2 via a 30-digit `mpmath.iv` interval-arithmetic winding-number certificate (`N = 720` arcs, `Re(W) in [0.61181651, 1.3881835]`, hence `W = 1`) and Cauchy tail bound (`max_{|z|=0.95} |g| <= 69.456229`, `69.456229 * 0.95^{-(n-2)} < 0.6456^{-(n-1)}` for all `n >= 15`), proving `c_n < 0` for every `n >= 4` together with exact rational checks for `4 <= n <= 20`.
- Added standalone certificate script `certify_winding_interval.py` (`--negative` exits 1, unknown flags exit 2).
- Expanded the even/odd asymmetry discussion in Section 3 to include both boundary singularities (`z = 1` contributing `+1`, `z = -1` contributing `(-1)^{n+1}`), giving the conditional parity law `c_n + u_*^{-(n-1)} -> 1 + (-1)^{n+1}` alongside exact recurrence residuals (`n = 19, 20, 199, 200`).
- Added row `n = 19` and a `Residual` column (`c_n + u_*^{-(n-1)}`) to Table 1.
- Updated `verify_dominant_zero.py` docstring to match the code (`6455/10000`, `6456/10000`, and `99/100..101/100`) and rejected unknown CLI flags with exit status `2`.
- Corrected `README.md` checksum filename (`SHA256SUMS`) and added verified Zenodo DOIs for the three companion references plus the citation for `m_cross`.
- Standardized the page-1 author signature block and included `B2AGI`, `Transoperability`, `Theory of Transoperability`, and `ToT` in the visible keywords line.

## Version 1.0.0

- Proved in two elementary lines that `h'(u) <= -u^2/(1-u)^2 - 1/(1+u)^2 < 0` for all `u in (0, 1)`, establishing uniqueness of the positive real zero `u_* in (0, 1)`.
- Certified the exact rational enclosure `u_* in (0.6455, 0.6456)` (with 20-digit value `u_* approx 0.64550046706338456939`, `1/u_* approx 1.54918555605290606340`, `h'(u_*) approx -4.564329`).
- Confirmed exact rational coefficients `c_n` through `n = 20` and strict negativity `c_n < 0` for all `4 <= n <= 20`.
- Added exact rational verifier `verify_dominant_zero.py` and two-panel Figure 1 (`raw/fig1_dominant_zero.png`).
