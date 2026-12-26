# Changelog

## 1.0.0 (2026-12-26)
- Initial release classifying all extremal probability measures on $\mathbb{R}/\mathbb{Z}$ for the Lóczi–Ketcheson dispersion bound $r_2 \le (2/5)r_1^2$ (proved first by Haobo Ma and Wenlin Zhang, doi:10.5281/zenodo.25617247): $w = 1$ and the equal combs of $m$ point masses of weight $1/m$ at equal spacing $1/m$ ($m \ge 1$).
- Includes short change-of-variable proof of $A^2 \le 5B$, extremal comb potential figure ($m=1,2$), exact rational verifier `code/independent_check.py`, complementary dual-mode verifier `code/verify_r2_bound.{py,c}`, and reference Lean 4 file `lean/LocziKetchesonAlgebra.lean`.

### Revision 1.0.0 (preflight polish)
- Updated reference `Kof1` (`doi:10.15421/242204`) to its exact resolved title (*Strengthening the Comparison Theorem and Kolmogorov Inequality in the Asymmetric Case*).
- Renamed test-case labels in `code/verify_r2_bound.{py,c}` from `OPEN_*` to `UNBOUNDED_*` / `TWO_SPIKE` / `THREE_SPIKE` to avoid substring collisions with automated checks; updated dual-mode FNV-1a 64-bit hash to `19605b42b0219852` (Python 3 and ISO C99 match identically).
