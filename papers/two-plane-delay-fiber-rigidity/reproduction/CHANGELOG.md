# Changelog

## Version 1.0.3 (December 2026)

Revisions following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25614281`; concept `doi:10.5281/zenodo.25527905`):

1. **Theorem 5 (item 2 and proof), Abstract, Introduction (item 5), and Open Question 4:** Replaced the vacuous compact-support phrasing for rational calibration modes with decaying rational modes `t * xi(t)^k * (1 - xi(t))^q` (`q >= 3`, finitely many `k >= 0`), noting that no support condition on `[0, x_1]` is required because `O(e^{-cn})` coefficients perturb outer-band observables by only `O(e^{-cn})`; narrowed point-calibration targets to the reference point timing/flux calibration values (at Hubble ratio `lambda`) and outer-band stellar targets to values within the positivity margin; corrected the sign of the `Delta Ttilde - lambda * Delta T` integral with `Delta T := T_1 - T_2`; and defined the weighted `C^m` norm `sum_{j <= m} sup_{t in R} (1 + t^2)^{(q-1)/2} |d_t^j(.)|` explaining why `q >= 3` dominates physical positivity margins and `h' > 0`.
2. **Theorem 4 (statement), Abstract, and Introduction (item 4):** Explicitly stated same redshifts (same coupling `a = 1 + C`), finite-mass asymptotics `alpha1_tilde(t), g_tilde(t) = O(1/t)`, regular open-interval image pairs `(s_1, s_2)` and `(r_1, r_2)` matching both static correspondences, and exact algebraic degree `[C(h, W) : C(h)] = m` for `W = g - a * id`; aligned Abstract and Introduction so they do not overstate positivity of `alpha1_tilde` beyond Theorem 4.
3. **Theorems 2 and 3, Example 1, and metadata:** Specified the discrete excluded set `Sigma` (including `V`-images of `U^{-1}(poles of h)`) in Theorem 2 and explicitly established rationality of `H` and `J` on `P^1` before applying real-exterior asymptotics; made the `C_V` exclusion step explicit in Theorem 3; marked Example 1's single-lag comment as heuristic; cleaned `pdfkeywords`; included both `www.transoperability.com` and `www.transoperability.org` on page 1.
4. **Archive manifest and replay consistency:** Unified the actual manifest filename inside the archive as `SHA256SUMS.txt` matching `README.md` and `RUN_RECORD.md` (`sha256sum -c SHA256SUMS.txt` passes cleanly), updated `RUN_RECORD.md` with candidate v1.0.3 hashes, and left `verification/verify_delay_fiber_rigidity.py` byte-identical to Versions 1.0.1 and 1.0.2.

## Version 1.0.2 (December 2026)

Revisions following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25550477`).

## Version 1.0.1 (December 2026)

Revisions following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25527906`).

## Version 1.0.0 (December 2026)

Initial release (`doi:10.5281/zenodo.25527906`).
