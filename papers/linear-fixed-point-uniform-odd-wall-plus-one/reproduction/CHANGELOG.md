# Changelog

## [1.0.1] - 2026-12-17
### Fixed
- Corrected the prose contribution of the `c` remainder pairs in the proof of Theorem 3.2 (`paper/main.tex`, line 188) from `(c/2) t^2 - 2 s t^2 + 2 mu_disc(c, st)` to `c t^2 - 2 s t^2 + 2 mu_disc(c, st)`, matching the exact identity in Equation (4).
- Restored math-mode notation in Acknowledgements (`\delta = 10`, `\cite{jung2026wall}--\cite{jung2026crit10}`).
- Fixed ASCII PDF `/Title` metadata (`n_0(2m+1) <= 2^m+1 for All m >= 4`) so superscripts and comparison operators render cleanly.
- Added previous-version DOI (`doi:10.5281/zenodo.25311136`) on its own line beneath `DOI pending archival assignment` on p. 1, promoted `Open questions` to a dedicated section, and added `CITATION.cff`, `LICENSE`, and `RUN_RECORD.md`.

## [1.0.0] - 2026-12-16
### Added
- Initial public release (`doi:10.5281/zenodo.25311136`).
- Uniform infinite-family proof of $n_0(2m + 1) \le 2^m + 1$ for all $m \ge 7$ (and hence all $m \ge 4$ when combined with certified finite cases $m \in \{4, 5, 6\}$).
- Closed-form Case 1 depth-$10$ tangent-envelope shifted-polynomial certificates ($12/12$ strictly positive in $x = n - 129 \ge 0$).
- Exact Case 2 subspace-rigidity identity with square completion and shifted quadratic $5y^2 + 1082y + 57192 > 0$ ($y = M - 128 \ge 0$).
- Strength-$3$ MacWilliams universal $\mathrm{gap}_2$ identity and zero-classification uniform Case 3 exclusion for all $1 \le \delta \le 10$.
- Standalone pure-integer, zero-division verifier `verification/verify_uniform_odd_wall_plus_one.py`.
